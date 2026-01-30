#!/usr/bin/env python3
"""
Email sending script for Side Project
Uses Namecheap Private Email SMTP
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# SMTP Configuration
SMTP_SERVER = "mail.privateemail.com"
SMTP_PORT = 587

def send_email(
    from_email: str,
    password: str,
    to_email: str,
    subject: str,
    body: str,
    html: bool = False
) -> bool:
    """Send an email via SMTP."""
    
    # Create message
    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = from_email
    msg["To"] = to_email
    
    # Attach body
    if html:
        msg.attach(MIMEText(body, "html"))
    else:
        msg.attach(MIMEText(body, "plain"))
    
    try:
        # Connect and send
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(from_email, password)
            server.send_message(msg)
        print(f"✓ Email sent to {to_email}")
        return True
    except Exception as e:
        print(f"✗ Failed to send email: {e}")
        return False


if __name__ == "__main__":
    import os
    
    # Load credentials from environment or prompt
    # In production, set these as environment variables or load from credentials/email.secrets
    from_email = os.environ.get("SIDEPROJECT_EMAIL", "dillon@sideproject.cc")
    password = os.environ.get("SIDEPROJECT_PASSWORD")
    
    if not password:
        print("Set SIDEPROJECT_PASSWORD environment variable or load from credentials/email.secrets")
        print("Example: export SIDEPROJECT_PASSWORD='your-password-here'")
        exit(1)
    
    # Test email
    send_email(
        from_email=from_email,
        password=password,
        to_email="me@dillonroberts.co.uk",
        subject="Hello from Side Project!",
        body="Hello world! 🎉\n\nThis is a test email sent from Cursor via Side Project HQ.\n\nIf you're reading this, the email setup works!"
    )

