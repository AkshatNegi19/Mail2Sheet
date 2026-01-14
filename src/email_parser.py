import base64
from email.utils import parsedate_to_datetime

MAX_CELL_CHARS = 49000  # safe margin below 50k


def truncate_text(text, limit=MAX_CELL_CHARS):
    if not text:
        return ""
    if len(text) > limit:
        return text[:limit] + "\n\n[TRUNCATED]"
    return text


def parse_email(msg):
    headers = msg["payload"]["headers"]
    data = {h["name"]: h["value"] for h in headers}

    body = ""
    payload = msg["payload"]

    if "parts" in payload:
        for part in payload["parts"]:
            if part["mimeType"] == "text/plain" and "data" in part["body"]:
                body = base64.urlsafe_b64decode(
                    part["body"]["data"]
                ).decode("utf-8", errors="ignore")
                break
    else:
        if "data" in payload["body"]:
            body = base64.urlsafe_b64decode(
                payload["body"]["data"]
            ).decode("utf-8", errors="ignore")

    body = truncate_text(body)  # ✅ APPLY TRUNCATION HERE

    return {
        "id": msg["id"],
        "from": data.get("From", ""),
        "subject": data.get("Subject", ""),
        "date": parsedate_to_datetime(
            data.get("Date")
        ).strftime("%Y-%m-%d %H:%M:%S"),
        "content": body
    }
