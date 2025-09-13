import os
import firebase_admin
from firebase_admin import credentials, messaging
import base64
import json

cred = credentials.Certificate(
    json.loads(base64.b64decode(os.environ["FIREBASE_ADMIN_CREDENTIAL"]))
)
app = firebase_admin.initialize_app(cred)


def send_notification(token: str, title: str, body: str):
    """
    Send a notification to a specific device using Firebase Cloud Messaging.
    """
    return messaging.send(
        messaging.Message(
            token=token,
            notification=messaging.Notification(
                title=title,
                body=body,
            ),
        ),
        app=app,
    )
