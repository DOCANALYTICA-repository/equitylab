import json
import pytest

def test_register_and_login_flow(client):
    # Register a new user
    resp = client.post('/register', data={
        'username': 'testuser',
        'password': 'password123',
        'email': 'test@example.com'
    }, follow_redirects=True)
    assert resp.status_code in (200, 302)
    # Login with the same credentials
    resp = client.post('/login', data={
        'username': 'testuser',
        'password': 'password123'
    }, follow_redirects=True)
    # Expect a redirect to dashboard or index
    assert resp.status_code in (200, 302)
