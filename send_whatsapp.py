import os


def send_whatsapp_message(to: str, msg: str) -> None:
    """Send a WhatsApp message through Vonage Messages API."""
    api_key = os.environ.get("VONAGE_API_KEY")
    api_secret = os.environ.get("VONAGE_API_SECRET")
    sender_number = os.environ.get("VONAGE_WHATSAPP_NUMBER")
    if not all((api_key, api_secret, sender_number)):
        raise RuntimeError(
            "Set VONAGE_API_KEY, VONAGE_API_SECRET and VONAGE_WHATSAPP_NUMBER."
        )
    if not to or not msg:
        raise ValueError("Recipient phone number and message are required.")

    import requests

    url = "https://messages-sandbox.nexmo.com/v1/messages"
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    payload = {
        "from": sender_number,
        "to": to,
        "message_type": "text",
        "text": msg + "\n~Neo Assistant",
        "channel": "whatsapp",
    }

    response = requests.post(
        url,
        auth=(api_key, api_secret),
        headers=headers,
        json=payload,
        timeout=20,
    )
    response.raise_for_status()
