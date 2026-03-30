import re
import pytest

def test_app_index_renders_guided_mode(client):
    # Access the app route that renders the guided UI
    resp = client.get('/app')
    assert resp.status_code == 200
    # Basic check for guided mode copy
    assert b"Guided Mode" in resp.data
    assert b"Stock Ticker Symbol" in resp.data
