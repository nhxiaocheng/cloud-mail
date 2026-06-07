#!/usr/bin/env python3
"""
Mail Helper — send digest email via SMTP.
Pure Python stdlib. Zero dependencies.
Supports Gmail (SMTP_SSL) and other SMTP providers.

Usage:
  python3 mail_helper.py send <html_file> "<subject>"
  python3 mail_helper.py send <html_file> "<subject>" <recipient>

Env vars (from .env file in same directory):
  SMTP_SERVER=smtp.gmail.com
  SMTP_PORT=465
  SMTP_USER=you@gmail.com
  SMTP_PASSWORD=xxxx xxxx xxxx xxxx
  MAIL_FROM=you@gmail.com
  MAIL_TO=you@gmail.com  (default recipient)
"""

import sys
import os
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ENV_FILE = os.path.join(SCRIPT_DIR, ".env")


def load_env():
    """Load key=value pairs from .env file into os.environ."""
    if not os.path.exists(ENV_FILE):
        return
    with open(ENV_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, _, val = line.partition("=")
                os.environ.setdefault(
                    key.strip(), val.strip().strip('"').strip("'")
                )


def get_smtp_config():
    load_env()

    server = os.environ.get("SMTP_SERVER", "smtp.gmail.com").strip()
    port = int(os.environ.get("SMTP_PORT", "465"))
    user = os.environ.get("SMTP_USER", "").strip()
    password = os.environ.get("SMTP_PASSWORD", "").strip()
    mail_from = os.environ.get("MAIL_FROM", user).strip()
    mail_to = os.environ.get("MAIL_TO", user).strip()

    if not user:
        print("ERROR: SMTP_USER is not set.")
        print(f"       Add it to {ENV_FILE}")
        sys.exit(1)
    if not password:
        print("ERROR: SMTP_PASSWORD is not set.")
        print(f"       Add it to {ENV_FILE}")
        sys.exit(1)

    return server, port, user, password, mail_from, mail_to


def send_digest(html_file, subject, recipient=None):
    server, port, user, password, mail_from, mail_to = get_smtp_config()

    if recipient:
        mail_to = recipient

    with open(html_file, "r", encoding="utf-8") as f:
        html = f.read()

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = mail_from
    msg["To"] = mail_to
    msg.attach(MIMEText(html, "html", "utf-8"))

    if port == 465:
        with smtplib.SMTP_SSL(server, port) as smtp:
            smtp.login(user, password)
            smtp.sendmail(mail_from, mail_to, msg.as_string())
    else:
        with smtplib.SMTP(server, port) as smtp:
            smtp.starttls()
            smtp.login(user, password)
            smtp.sendmail(mail_from, mail_to, msg.as_string())

    print(f"Digest sent to {mail_to}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    cmd = sys.argv[1]

    if cmd == "send" and len(sys.argv) >= 4:
        recipient = sys.argv[4] if len(sys.argv) >= 5 else None
        send_digest(sys.argv[2], sys.argv[3], recipient)
    else:
        print(__doc__)
        sys.exit(1)
