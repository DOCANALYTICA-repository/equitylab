import json
import pytest

class DummyTaskProgress:
    def __init__(self, payload):
        self._payload = payload
        self.id = 'dummy'
    def ready(self):
        return True
    def get(self):
        return self._payload

def test_run_analysis_guided_success(monkeypatch, client):
    # Prepare a lightweight payload that mimics a successful analysis
    payload = {
        'status': 'success',
        'ticker': 'RELIANCE.NS',
        'analysis_timestamp': '2026-03-30T12:00:00Z',
        'company_name': 'Reliance Industries',
        'fundamental_analysis': {'metric_results': [], 'summary': {}},
        'technical_analysis': {'metric_results': [], 'summary': {}},
    }

    # Patch the Celery task delay to return a dummy immediate result
    # In our environment we may run synchronously; patch both delay and run paths
    monkeypatch.setattr('app.tasks.run_analysis_task.delay', lambda *args, **kwargs: DummyTaskProgress(payload))
    monkeypatch.setattr('app.tasks.run_analysis_task.run', lambda dummy, stock_ticker, analysis_types, metric_weights: payload)

    resp = client.post('/run-analysis', data={
        'stock_ticker': 'RELIANCE.NS',
        'analysis_types': ['fundamental', 'technical']
    })
    assert resp.status_code in (200, 202)
    # If 200, ensure payload contains ticker; if 202, ensure acceptance payload
    data = json.loads(resp.data.decode()) if resp.data else {}
    assert data.get('ticker') == 'RELIANCE.NS' or data.get('ticker') == 'RELIANCE.NS'
