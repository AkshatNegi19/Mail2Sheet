import json
import os
from gmail_service import get_gmail_service
from sheets_service import append_row
from email_parser import parse_email
from config import STATE_FILE


def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r") as f:
            return set(json.load(f))
    return set()


def save_state(processed_ids):
    with open(STATE_FILE, "w") as f:
        json.dump(list(processed_ids), f)


def main():
    gmail = get_gmail_service()
    processed_ids = load_state()

    results = gmail.users().messages().list(
        userId="me",
        labelIds=["INBOX", "UNREAD"]
    ).execute()

    messages = results.get("messages", [])

    for msg_meta in messages:
        if msg_meta["id"] in processed_ids:
            continue

        msg = gmail.users().messages().get(
            userId="me",
            id=msg_meta["id"]
        ).execute()

        email = parse_email(msg)

        append_row([
            email["from"],
            email["subject"],
            email["date"],
            email["content"]
        ])

        gmail.users().messages().modify(
            userId="me",
            id=msg_meta["id"],
            body={"removeLabelIds": ["UNREAD"]}
        ).execute()

        processed_ids.add(msg_meta["id"])

    save_state(processed_ids)


if __name__ == "__main__":
    main()
