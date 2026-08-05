import pytest
import os
from ubn.data_loader import load_recipients


def test_load_recipients():
    csv_path = os.path.join(os.path.dirname(__file__), "recipients.csv")
    recipients = load_recipients(csv_path)
    assert len(recipients) == 2
    assert recipients[0]["email"] == "test1@example.com"
    assert recipients[1]["email"] == "test2@example.com"
