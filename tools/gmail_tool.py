import os
import base64

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from email.mime.text import MIMEText

# Gmail API scope
SCOPES = ["https://www.googleapis.com/auth/gmail.modify"]

# Authenticate Gmail
def authenticate_gmail():

    creds = None

    # Token file stores login session
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file(
            "token.json",
            SCOPES
        )

    # Login flow
    if not creds or not creds.valid:

        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())

        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials/credentials.json",
                SCOPES
            )

            creds = flow.run_local_server(port=0)

        # Save token
        with open("token.json", "w") as token:
            token.write(creds.to_json())

    return build("gmail", "v1", credentials=creds)

# Fetch unread emails
def get_unread_emails():

    service = authenticate_gmail()

    results = service.users().messages().list(
        userId="me",
        labelIds=["UNREAD"],
        maxResults=2
    ).execute()

    messages = results.get("messages", [])

    email_data = []

    if not messages:
        return ["No unread emails found."]

    for message in messages:

        msg = service.users().messages().get(
            userId="me",
            id=message["id"]
        ).execute()

        payload = msg["payload"]
        headers = payload["headers"]

        subject = "No Subject"
        sender = "Unknown Sender"

        for header in headers:

            if header["name"] == "Subject":
                subject = header["value"]

            elif header["name"] == "From":
                sender = header["value"]

        email_summary = f"""
        From: {sender}
        Subject: {subject}
        """

        email_data.append(email_summary)
    return email_data

# Send email function
def send_email(to_email, subject, body):

    service = authenticate_gmail()

    # Create email message
    message = MIMEText(body)

    message["to"] = to_email
    message["subject"] = subject

    # Encode message
    raw_message = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode()

    send_message = {
        "raw": raw_message
    }

    # Send email
    sent_message = service.users().messages().send(
        userId="me",
        body=send_message
    ).execute()

    return sent_message