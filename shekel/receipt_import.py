import base64
import hashlib
from email import policy
from email.parser import BytesParser
from html.parser import HTMLParser
from pathlib import Path

from . import ocr


MAX_EMAIL_TEXT = 60_000


class EmailText(HTMLParser):
    blocks = {"article", "br", "div", "li", "p", "section", "td", "th", "tr", "ul", "ol"}
    ignored = {"head", "script", "style", "template"}

    def __init__(self):
        super().__init__()
        self.parts = []
        self.skip = None

    def handle_starttag(self, tag, attrs):
        if self.skip is None:
            if tag in self.ignored:
                self.skip = tag
            elif tag in self.blocks:
                self.parts.append("\n" if tag not in {"td", "th"} else " | ")

    def handle_endtag(self, tag):
        if tag == self.skip:
            self.skip = None
        elif self.skip is None and tag in self.blocks - {"td", "th"}:
            self.parts.append("\n")

    def handle_data(self, data):
        if self.skip is None:
            self.parts.append(data)


def email_receipt(payload):
    try:
        message = BytesParser(policy=policy.default).parsebytes(payload)
        if not any(message[name] for name in ("From", "To", "Subject", "Date", "MIME-Version", "Content-Type")):
            raise ocr.ScanError("invalid_email_import")
        attachments = []
        for part in message.iter_attachments():
            name = (part.get_filename() or "").lower()
            if part.get_content_type() == "application/pdf" or name.endswith(".pdf"):
                attachments.append(("pdf", part.get_payload(decode=True) or b""))
            elif part.get_content_disposition() == "attachment" and part.get_content_type().startswith("image/"):
                attachments.append(("image", part.get_payload(decode=True) or b""))
        if len(attachments) > 1:
            raise ocr.ScanError("import_multiple_attachments")
        if attachments:
            return attachments[0]
        body = message.get_body(preferencelist=("plain", "html"))
        if body is None:
            raise ocr.ScanError("invalid_email_import")
        content = body.get_content()
        if body.get_content_subtype() == "html":
            if len(content) > MAX_EMAIL_TEXT * 10:
                raise ocr.ScanError("invalid_email_import")
            parser = EmailText()
            parser.feed(content)
            parser.close()
            content = "".join(parser.parts)
    except (LookupError, TypeError, ValueError, RecursionError) as exc:
        raise ocr.ScanError("invalid_email_import") from exc
    return "text", content


def extract(upload, email_text, provider_factory):
    if upload:
        payload = upload.read()
        extension = Path(upload.filename).suffix.lower()
        if extension == ".eml":
            kind, payload = email_receipt(payload)
        elif extension == ".pdf":
            kind = "pdf"
        else:
            raise ocr.ScanError("invalid_import")
    else:
        kind, payload = "text", email_text
    if kind == "text":
        payload = payload.strip() if isinstance(payload, str) else ""
        if not payload or len(payload) > MAX_EMAIL_TEXT:
            raise ocr.ScanError("invalid_email_import")
        draft = provider_factory().extract_text(payload)
        source = "\n".join(" ".join(line.split()) for line in payload.splitlines() if line.strip()).encode()
    else:
        source = payload
        if kind == "pdf":
            if not payload.startswith(b"%PDF-"):
                raise ocr.ScanError("invalid_pdf_import")
            draft = provider_factory().extract_pdf(payload)
        else:
            draft = ocr.scan(payload, provider_factory)
    result = {**draft, "importFingerprint": hashlib.sha256(source).hexdigest()}
    if kind == "image":
        result["photoPreview"] = base64.b64encode(ocr.compact_receipt_photo(payload)).decode("ascii")
    return result
