import os
import unittest
from unittest.mock import patch

from functions.emailsender import send_email
from send_whatsapp import send_whatsapp_message


class IntegrationConfigurationTests(unittest.TestCase):
    @patch.dict(os.environ, {}, clear=True)
    def test_email_sender_fails_closed_without_credentials(self):
        with self.assertRaisesRegex(RuntimeError, "NEO_EMAIL"):
            send_email("recipient@example.com", "Subject", "Body")

    @patch.dict(os.environ, {}, clear=True)
    def test_whatsapp_sender_fails_closed_without_credentials(self):
        with self.assertRaisesRegex(RuntimeError, "VONAGE_API_KEY"):
            send_whatsapp_message("919999999999", "Hello")

    @patch.dict(
        os.environ,
        {"NEO_EMAIL": "sender@example.com", "NEO_EMAIL_APP_PASSWORD": "test-password"},
        clear=True,
    )
    def test_email_sender_rejects_invalid_recipient_before_network_call(self):
        with self.assertRaisesRegex(ValueError, "valid recipient"):
            send_email("not-an-email", "Subject", "Body")

    @patch.dict(
        os.environ,
        {
            "VONAGE_API_KEY": "test-key",
            "VONAGE_API_SECRET": "test-secret",
            "VONAGE_WHATSAPP_NUMBER": "14150000000",
        },
        clear=True,
    )
    def test_whatsapp_sender_rejects_empty_message_before_network_call(self):
        with self.assertRaisesRegex(ValueError, "required"):
            send_whatsapp_message("919999999999", "")


if __name__ == "__main__":
    unittest.main()
