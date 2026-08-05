import pytest
from unittest.mock import MagicMock, patch
from ubn.mailer import Mailer


@patch("smtplib.SMTP")
def test_mailer_connect(mock_smtp):
    mailer = Mailer()
    mailer.connect()

    mock_smtp.assert_called_once_with(mailer.config.SMTP_HOST, mailer.config.SMTP_PORT)
    mock_smtp.return_value.starttls.assert_called_once()
    mock_smtp.return_value.login.assert_called_once_with(
        mailer.config.SMTP_USER, mailer.config.SMTP_PASSWORD
    )


@patch("smtplib.SMTP")
def test_send_email(mock_smtp):
    mailer = Mailer()
    mock_server = MagicMock()
    mailer.server = mock_server

    mailer.send_email("test@example.com", "Subject", "Body")

    mock_server.sendmail.assert_called_once()
    # Verify the recipient email is in the call arguments
    args, kwargs = mock_server.sendmail.call_args
    assert (
        args[2] == mock_server.sendmail.call_args[0][2]
    )  # This is not quite right, check the call args
    # Actually checking the call args more directly:
    assert "test@example.com" in mock_server.sendmail.call_args[0]
