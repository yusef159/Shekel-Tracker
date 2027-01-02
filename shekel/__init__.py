import hashlib
import json
import os
from datetime import date
from functools import partial
from pathlib import Path

import click
from flask import Flask, Response, abort, jsonify, render_template, request, send_from_directory

from . import analytics, ocr, receipt_import, shopping, storage

PREFERENCE_OPTIONS = {"language": ("en", "he"), "theme": ("light", "dark"), "scan_model": tuple(ocr.SCAN_MODELS)}
DEFAULT_PREFERENCES = {name: values[0] for name, values in PREFERENCE_OPTIONS.items()}


def _asset_version(static_folder):
    root = Path(static_folder)
    digest = hashlib.sha256()
    for path in sorted(root.rglob("*")):
        if path.is_file():
            digest.update(path.relative_to(root).as_posix().encode() + b"\0")
            with path.open("rb") as asset:
                digest.update(hashlib.file_digest(asset, "sha256").digest())
    return digest.hexdigest()[:16]


def create_app(config=None):
    app = Flask(__name__, static_url_path="/static")
    app.config.from_mapping(
        DATABASE=os.getenv("SHEKEL_DATABASE", "data/shekel.sqlite3"),
        OCR_PROVIDER=ocr.MistralReceiptProvider,
        MAX_CONTENT_LENGTH=16 * 1024 * 1024,
    )
    if config:
        app.config.update(config)
    storage.initialize(app.config["DATABASE"])
    asset_version = _asset_version(app.static_folder)

    @app.before_request
    def require_request_header():
        if request.method in ("POST", "PUT", "DELETE") and request.headers.get("X-Shekel-Request") != "1":
            return jsonify(error="invalid_request"), 403
        return None

    @app.after_request
    def privacy(response):
        response.headers["Cache-Control"] = "no-store"
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; "
            "img-src 'self' blob:; object-src 'none'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'"
        )
        return response

    @app.get("/")
    @app.get("/static/index.html")
    def index():
        return render_template("index.html", asset_version=asset_version)

    @app.get("/static/releases/<version>/<path:filename>")
    def release_asset(version, filename):
        if version != asset_version:
            abort(404)
        return send_from_directory(app.static_folder, filename)

    @app.get("/sw.js")
    def worker():
        return send_from_directory(app.static_folder, "sw.js", mimetype="application/javascript")

    @app.get("/healthz")
    def health():
        with storage.connect(app.config["DATABASE"]) as db:
            db.execute("SELECT 1 FROM receipts LIMIT 1").fetchone()
        return jsonify(status="ok")

    @app.route("/api/settings", methods=["GET", "POST"])
    def settings():
        changes = None
        if request.method == "POST":
            changes = request.get_json(silent=True)
            if not isinstance(changes, dict) or not changes or any(
                value not in PREFERENCE_OPTIONS.get(name, ()) for name, value in changes.items()
            ):
                return jsonify(error="invalid_settings"), 422
        saved = storage.preferences(app.config["DATABASE"], changes)
        return jsonify({name: saved.get(name, default) for name, default in DEFAULT_PREFERENCES.items()})

    @app.delete("/api/settings/data")
    def delete_all_data():
        storage.delete_all_data(app.config["DATABASE"])
        return jsonify(DEFAULT_PREFERENCES)

    @app.get("/api/scan/models")
    def scan_models():
        return jsonify(models=[
            {"id": model, "name": name, "provider": provider, "configured": bool(os.getenv(key_env, "").strip())}
            for model, (name, provider, key_env) in ocr.SCAN_MODELS.items()
        ], default=ocr.MistralReceiptProvider.model)

    @app.post("/api/scan")
    @app.post("/api/import-receipt")
    def scan():
        upload = request.files.get("receipt")
        importing = request.path == "/api/import-receipt"
        email_text = request.form.get("email_text")
        if (not importing and not upload) or (importing and bool(upload) == bool(email_text)):
            return jsonify(error="invalid_import" if importing else "image_format"), 400
        model = request.form.get("model")
        if model is None:
            model = storage.preferences(app.config["DATABASE"]).get("scan_model", DEFAULT_PREFERENCES["scan_model"])
        if model not in ocr.SCAN_MODELS:
            return jsonify(error="invalid_scan_model"), 400
        provider_factory = (app.config["OCR_PROVIDER"] if model == ocr.MistralReceiptProvider.model
                            else partial(ocr.GeminiReceiptProvider, model))
        try:
            if importing:
                draft = receipt_import.extract(upload, email_text, provider_factory)
            else:
                payload = upload.read()
                draft = ocr.scan(payload, provider_factory)
                draft["importFingerprint"] = hashlib.sha256(payload).hexdigest()
        except ocr.ScanUnavailable as error:
            return jsonify(error=str(error)), 503
        except ocr.ScanError as error:
            return jsonify(error=str(error)), 422
        for item in draft["items"]:
            item["category"] = storage.normalize_category(item.get("category"), item["name"])
        matches = storage.scan_duplicate_matches(app.config["DATABASE"], draft)
        if matches:
            draft["duplicateMatches"] = matches
        return jsonify(draft)

    @app.errorhandler(413)
    def too_large(_error):
        return jsonify(error="image_size"), 413

    @app.get("/api/journal")
    def journal():
        month = request.args.get("month", date.today().isoformat()[:7])
        compare = request.args.get("compare")
        trend_range = request.args.get("range", "6m")
        try:
            analytics.validate_month(month)
            if compare is not None:
                analytics.validate_month(compare)
        except ValueError:
            return jsonify(error="invalid_date"), 400
        if trend_range not in analytics.TREND_RANGES:
            return jsonify(error="invalid_trend_range"), 400
        if compare is not None:
            return jsonify(analytics.overview(app.config["DATABASE"], month, compare, trend_range))
        return jsonify(storage.journal(app.config["DATABASE"], month))

    @app.get("/api/spending-trend")
    def spending_trend():
        month = request.args.get("month", date.today().isoformat()[:7])
        trend_range = request.args.get("range", "6m")
        try:
            analytics.validate_month(month)
        except ValueError:
            return jsonify(error="invalid_date"), 400
        if trend_range not in analytics.TREND_RANGES:
            return jsonify(error="invalid_trend_range"), 400
        return jsonify(analytics.spending_trend(app.config["DATABASE"], month, trend_range))

    @app.route("/api/budgets", methods=["GET", "POST"])
    def monthly_budgets():
        try:
            month = analytics.validate_month(request.args.get("month"))
        except ValueError:
            return jsonify(error="invalid_date"), 400
        changes = None
        if request.method == "POST":
            changes = request.get_json(silent=True)
            if not isinstance(changes, dict):
                return jsonify(error="invalid_budget"), 422
        try:
            return jsonify(analytics.budgets(app.config["DATABASE"], month, changes))
        except storage.ValidationError as error:
            return jsonify(error=str(error)), 422

    @app.get("/api/receipts")
    def list_receipts():
        month = request.args.get("month")
        if month is not None:
            try:
                analytics.validate_month(month)
            except ValueError:
                return jsonify(error="invalid_date"), 400
        return jsonify(storage.receipts(app.config["DATABASE"], month))

    @app.get("/api/store-purchases")
    def store_purchases():
        merchant_key = request.args.get("merchant")
        if merchant_key is None:
            return jsonify(error="invalid_merchant"), 400
        return jsonify(storage.store_purchases(app.config["DATABASE"], merchant_key))

    @app.post("/api/receipts")
    @app.put("/api/receipts/<int:receipt_id>")
    def save_receipt(receipt_id=None):
        try:
            photo = None
            if request.is_json:
                draft = request.get_json(silent=True)
            elif request.mimetype == "multipart/form-data":
                draft_file = request.files.get("draft")
                upload = request.files.get("photo")
                if draft_file is None or upload is None:
                    return jsonify(error="invalid_request"), 400
                draft = json.load(draft_file)
                photo = ocr.compact_receipt_photo(upload.read())
            else:
                return jsonify(error="invalid_request"), 415
            receipt = storage.save(app.config["DATABASE"], draft, receipt_id=receipt_id, photo=photo)
        except storage.DuplicateImport as error:
            return jsonify(error="duplicate_import", matches=error.matches), 409
        except (storage.ValidationError, ocr.ScanError) as error:
            return jsonify(error=str(error)), 422
        except (json.JSONDecodeError, UnicodeDecodeError):
            return jsonify(error="invalid_request"), 400
        if receipt is None:
            return jsonify(error="not_found"), 404
        return jsonify(id=receipt), 201 if receipt_id is None else 200

    @app.get("/api/receipts/<int:receipt_id>")
    def get_receipt(receipt_id):
        receipt = storage.detail(app.config["DATABASE"], receipt_id)
        return jsonify(receipt) if receipt else (jsonify(error="not_found"), 404)

    @app.get("/api/receipts/<int:receipt_id>/photo")
    def get_receipt_photo(receipt_id):
        photo = storage.receipt_photo(app.config["DATABASE"], receipt_id)
        return Response(photo, mimetype="image/jpeg") if photo else (jsonify(error="not_found"), 404)

    @app.delete("/api/receipts/<int:receipt_id>")
    def delete_receipt(receipt_id):
        storage.delete_receipt(app.config["DATABASE"], receipt_id)
        return "", 204

    @app.get("/api/products")
    def products():
        category = request.args.get("category", "")
        if category and category not in storage.CATEGORY_NAMES:
            return jsonify(error="invalid_category"), 400
        return jsonify(storage.products(app.config["DATABASE"], request.args.get("q", "")[:160],
                                        comparable=request.args.get("compare") == "1", category=category))

    @app.get("/api/shopping-list")
    def shopping_list():
        return jsonify(shopping.shopping_list(app.config["DATABASE"]))

    @app.post("/api/shopping-list/items")
    @app.put("/api/shopping-list/items/<int:item_id>")
    def save_shopping_item(item_id=None):
        try:
            saved = shopping.save_item(app.config["DATABASE"], request.get_json(silent=True), item_id)
        except storage.ValidationError as error:
            return jsonify(error=str(error)), 422
        if saved is None:
            return jsonify(error="shopping_item_missing"), 404
        return jsonify(id=saved), 201 if item_id is None else 200

    @app.delete("/api/shopping-list/items/<int:item_id>")
    def delete_shopping_item(item_id):
        shopping.delete_item(app.config["DATABASE"], item_id)
        return "", 204

    @app.get("/api/products/<int:product_id>/prices")
    def prices(product_id):
        return jsonify(storage.prices(app.config["DATABASE"], product_id, summary=request.args.get("summary") == "1"))

    @app.get("/api/product-link-suggestions")
    def product_link_suggestions():
        return jsonify(storage.comparison_suggestions(app.config["DATABASE"]))

    @app.post("/api/product-links")
    @app.post("/api/product-link-suggestions/dismiss", defaults={"dismiss": True})
    def link_products(dismiss=False):
        payload = request.get_json(silent=True)
        keys = payload.get("keys") if isinstance(payload, dict) else None
        if (not isinstance(keys, list) or len(keys) != 2
                or any(not isinstance(key, str) or not key for key in keys) or keys[0] == keys[1]):
            return jsonify(error="invalid_product_link"), 422
        database = app.config["DATABASE"]
        if dismiss:
            saved = storage.dismiss_comparison_suggestion(database, *keys)
        else:
            name = payload.get("name")
            if not isinstance(name, str) or not name:
                return jsonify(error="invalid_product_link_name"), 422
            try:
                saved = storage.link_products(database, *keys, name)
            except storage.ValidationError as error:
                return jsonify(error=str(error)), 422
        if not saved:
            return jsonify(error="product_unavailable"), 404
        return "", 204

    @app.delete("/api/product-links/<int:link_id>")
    def unlink_products(link_id):
        storage.unlink_products(app.config["DATABASE"], link_id)
        return "", 204

    @app.get("/api/price-alerts")
    def price_alerts():
        return jsonify(storage.price_alerts(app.config["DATABASE"]))

    @app.post("/api/price-alerts/settings")
    def price_alert_settings():
        try:
            return jsonify(storage.alert_settings(app.config["DATABASE"], request.get_json(silent=True)))
        except storage.ValidationError as error:
            return jsonify(error=str(error)), 422

    @app.post("/api/price-alerts/read")
    def read_price_alerts():
        storage.mark_price_alerts_read(app.config["DATABASE"])
        return "", 204

    @app.cli.command("backup")
    @click.argument("destination", type=click.Path(path_type=Path))
    def backup(destination):
        """Write a consistent SQLite backup to a new file."""
        os.umask(0o077)
        storage.backup(app.config["DATABASE"], destination)
        click.echo(f"Backup written to {destination}")

    return app
