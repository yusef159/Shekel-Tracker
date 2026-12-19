import hmac
import os
from datetime import date
from functools import partial
from pathlib import Path

import click
from flask import Flask, Response, jsonify, request, send_from_directory

from . import ocr, storage


def create_app(config=None):
    app = Flask(__name__, static_url_path="/static")
    app.config.from_mapping(
        DATABASE=os.getenv("SHEKEL_DATABASE", "data/shekel.sqlite3"),
        PASSWORD=os.getenv("SHEKEL_PASSWORD", ""),
        USERNAME=os.getenv("SHEKEL_USERNAME", "shekel"),
        REQUIRE_AUTH=os.getenv("SHEKEL_REQUIRE_AUTH") == "1",
        OCR_PROVIDER=ocr.MistralReceiptProvider,
        MAX_CONTENT_LENGTH=16 * 1024 * 1024,
    )
    if config:
        app.config.update(config)
    if app.config["REQUIRE_AUTH"] and len(app.config["PASSWORD"]) < 16:
        raise RuntimeError("Set SHEKEL_PASSWORD to at least 16 characters.")
    storage.initialize(app.config["DATABASE"])

    @app.before_request
    def authenticate():
        if request.endpoint == "health":
            return None
        password = app.config["PASSWORD"]
        auth = request.authorization
        if password and (
            not auth or auth.type != "basic"
            or not hmac.compare_digest((auth.username or "").encode(), app.config["USERNAME"].encode())
            or not hmac.compare_digest((auth.password or "").encode(), password.encode())
        ):
            return Response("Authentication required", 401, {"WWW-Authenticate": 'Basic realm="Shekel Tracker"'})
        if request.method == "POST" and request.headers.get("X-Shekel-Request") != "1":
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
    def index():
        return send_from_directory(app.static_folder, "index.html")

    @app.get("/sw.js")
    def worker():
        return send_from_directory(app.static_folder, "sw.js", mimetype="application/javascript")

    @app.get("/healthz")
    def health():
        with storage.connect(app.config["DATABASE"]) as db:
            db.execute("SELECT 1 FROM receipts LIMIT 1").fetchone()
        return jsonify(status="ok")

    @app.get("/api/scan/models")
    def scan_models():
        return jsonify(models=[
            {"id": model, "name": name, "provider": provider, "configured": bool(os.getenv(key_env, "").strip())}
            for model, (name, provider, key_env) in ocr.SCAN_MODELS.items()
        ], default=ocr.MistralReceiptProvider.model)

    @app.post("/api/scan")
    def scan():
        image = request.files.get("receipt")
        if not image:
            return jsonify(error="image_format"), 400
        model = request.form.get("model", ocr.MistralReceiptProvider.model)
        if model not in ocr.SCAN_MODELS:
            return jsonify(error="invalid_scan_model"), 400
        provider_factory = (app.config["OCR_PROVIDER"] if model == ocr.MistralReceiptProvider.model
                            else partial(ocr.GeminiReceiptProvider, model))
        try:
            draft = ocr.scan(image.read(), provider_factory)
        except ocr.ScanUnavailable as error:
            return jsonify(error=str(error)), 503
        except ocr.ScanError as error:
            return jsonify(error=str(error)), 422
        for item in draft["items"]:
            category = item.get("category")
            if category not in storage.CATEGORY_NAMES or category == "other":
                item["category"] = storage.categorize(item["name"])
        return jsonify(draft)

    @app.errorhandler(413)
    def too_large(_error):
        return jsonify(error="image_size"), 413

    @app.get("/api/journal")
    def journal():
        month = request.args.get("month", date.today().isoformat()[:7])
        try:
            if len(month) != 7 or date.fromisoformat(month + "-01").isoformat()[:7] != month:
                raise ValueError
        except ValueError:
            return jsonify(error="invalid_date"), 400
        return jsonify(storage.journal(app.config["DATABASE"], month))

    @app.post("/api/receipts")
    def save_receipt():
        if not request.is_json:
            return jsonify(error="invalid_request"), 415
        try:
            receipt = storage.save(app.config["DATABASE"], request.get_json(silent=True))
        except storage.ValidationError as error:
            return jsonify(error=str(error)), 422
        return jsonify(id=receipt), 201

    @app.get("/api/receipts/<int:receipt_id>")
    def get_receipt(receipt_id):
        receipt = storage.detail(app.config["DATABASE"], receipt_id)
        return jsonify(receipt) if receipt else (jsonify(error="not_found"), 404)

    @app.get("/api/products")
    def products():
        return jsonify(storage.products(app.config["DATABASE"], request.args.get("q", "")[:160]))

    @app.get("/api/products/<int:product_id>/prices")
    def prices(product_id):
        return jsonify(storage.prices(app.config["DATABASE"], product_id))

    @app.cli.command("backup")
    @click.argument("destination", type=click.Path(path_type=Path))
    def backup(destination):
        """Write a consistent SQLite backup to a new file."""
        os.umask(0o077)
        storage.backup(app.config["DATABASE"], destination)
        click.echo(f"Backup written to {destination}")

    return app
