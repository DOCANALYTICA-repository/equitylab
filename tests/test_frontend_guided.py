import re
import pytest

def test_app_index_renders_guided_mode(authenticated_client):
    # Access the app route that renders the guided UI
    resp = authenticated_client.get('/app')
    assert resp.status_code == 200
    # Basic checks for guided mode copy and a primary CTA
    assert b"Guided Mode" in resp.data
    assert b"Analyze" in resp.data or b"Anal" in resp.data
