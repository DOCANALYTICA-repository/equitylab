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

def test_run_analysis_guided_success(monkeypatch, authenticated_client):
    # Prepare a lightweight payload that mimics a successful analysis
    payload = {
        'status': 'success',
        'ticker': 'RELIANCE.NS',
        'analysis_timestamp': '2026-03-30T12:00:00Z',
        'company_name': 'Reliance Industries',
        'fundamental_analysis': {'metric_results': [], 'summary': {}},
        'technical_analysis': {'metric_results': [], 'summary': {}},
    }

    # Patch both execution paths because pytest mode uses Celery's synchronous apply()
    monkeypatch.setattr('app.tasks.run_analysis_task.delay', lambda *args, **kwargs: DummyTaskProgress(payload))
    monkeypatch.setattr('app.tasks.run_analysis_task.apply', lambda *args, **kwargs: DummyTaskProgress(payload))
    monkeypatch.setattr('app.tasks.run_analysis_task.run', lambda *args, **kwargs: payload)

    resp = authenticated_client.post('/run-analysis', data={
        'stock_ticker': 'RELIANCE.NS',
        'analysis_types': ['fundamental', 'technical'],
        'learning_mode': 'guided'
    })
    assert resp.status_code in (200, 202)
    # If 200, ensure payload contains ticker; if 202, ensure acceptance payload
    data = json.loads(resp.data.decode()) if resp.data else {}
    assert data.get('ticker') == 'RELIANCE.NS' or data.get('ticker') == 'RELIANCE.NS'


def test_run_analysis_rejects_unknown_analysis_type(authenticated_client):
    resp = authenticated_client.post('/run-analysis', data={
        'stock_ticker': 'RELIANCE.NS',
        'analysis_types': ['fundamental', 'macro']
    })

    assert resp.status_code == 400
    data = json.loads(resp.data.decode())
    assert data.get('status') == 'error'
    assert 'unsupported analysis type' in data.get('message', '').lower()


def test_run_analysis_returns_partial_results(monkeypatch, authenticated_client):
    partial_payload = {
        'status': 'success',
        'analysis_status': 'partial',
        'ticker': 'RELIANCE.NS',
        'analysis_timestamp': '2026-03-30T12:00:00Z',
        'analysis_types': ['fundamental', 'technical'],
        'learning_mode': 'guided',
        'warnings': ['Current context unavailable: simulated outage'],
        'fundamental_analysis': {'metric_results': [], 'summary': {}},
        'technical_analysis': {'metric_results': [], 'summary': {}},
    }

    monkeypatch.setattr('app.tasks.run_analysis_task.delay', lambda *args, **kwargs: DummyTaskProgress(partial_payload))
    monkeypatch.setattr('app.tasks.run_analysis_task.apply', lambda *args, **kwargs: DummyTaskProgress(partial_payload))
    monkeypatch.setattr('app.tasks.run_analysis_task.run', lambda *args, **kwargs: partial_payload)

    resp = authenticated_client.post('/run-analysis', data={
        'stock_ticker': 'RELIANCE.NS',
        'analysis_types': ['fundamental', 'technical'],
        'learning_mode': 'quick'
    })

    assert resp.status_code in (200, 202)
    data = json.loads(resp.data.decode()) if resp.data else {}
    assert data.get('analysis_status') == 'partial'
    assert data.get('warnings')


def test_run_analysis_includes_compare_context(monkeypatch, authenticated_client):
    from app import app as flask_app
    from app.extensions import db
    from app.models import User, AnalysisHistory

    with flask_app.app_context():
        db.create_all()
        user = User(username='compare_user', email='compare@example.com', password_hash='hash')
        db.session.add(user)
        db.session.commit()
        user_id = user.id

        previous = AnalysisHistory(
            user_id=user_id,
            ticker='RELIANCE.NS',
            company_name='Reliance Industries',
            learning_mode='guided',
            analysis_status='complete'
        )
        previous.set_snapshot({
            'ticker': 'RELIANCE.NS',
            'learning_mode': 'guided',
            'analysis_status': 'complete',
            'alignment_classification': 'aligned_bullish',
            'fundamental_overview': 'Older fundamental picture',
            'technical_overview': 'Older technical picture',
            'warnings': []
        })
        db.session.add(previous)
        db.session.commit()

    with authenticated_client.session_transaction() as sess:
        sess['user_id'] = user_id

    payload = {
        'status': 'success',
        'ticker': 'RELIANCE.NS',
        'analysis_timestamp': '2026-03-30T12:00:00Z',
        'company_name': 'Reliance Industries',
        'learning_mode': 'deep',
        'analysis_status': 'complete',
        'analysis_types': ['fundamental', 'technical'],
        'fundamental_analysis': {
            'metric_results': [],
            'summary': {'overall_fundamental_quality': 'New fundamental picture'}
        },
        'technical_analysis': {
            'metric_results': [],
            'summary': {'overall_technical_state': 'New technical picture'}
        },
        'signal_alignment': {
            'alignment_classification': 'conflicted',
            'dominant_signals': [],
            'conflicting_signals': []
        },
        'industry_context': {'sector': 'Conglomerates'},
        'current_affairs_context': {'context_status': 'simulated'}
    }

    monkeypatch.setattr('app.tasks.run_analysis_task.delay', lambda *args, **kwargs: DummyTaskProgress(payload))
    monkeypatch.setattr('app.tasks.run_analysis_task.apply', lambda *args, **kwargs: DummyTaskProgress(payload))
    monkeypatch.setattr('app.tasks.run_analysis_task.run', lambda *args, **kwargs: payload)

    resp = authenticated_client.post('/run-analysis', data={
        'stock_ticker': 'RELIANCE.NS',
        'analysis_types': ['fundamental', 'technical'],
        'learning_mode': 'deep'
    })

    assert resp.status_code in (200, 202)
    data = json.loads(resp.data.decode()) if resp.data else {}
    assert data.get('comparison_summary')
    assert any('changed' in item.lower() or 'similar' in item.lower() for item in data.get('comparison_summary', []))


def test_run_analysis_handles_null_previous_snapshot(monkeypatch, authenticated_client):
    from app import app as flask_app
    from app.extensions import db
    from app.models import User, AnalysisHistory

    with flask_app.app_context():
        db.create_all()
        user = User(username='null_snapshot_user', email='nullsnapshot@example.com', password_hash='hash')
        db.session.add(user)
        db.session.commit()
        user_id = user.id

        previous = AnalysisHistory(
            user_id=user_id,
            ticker='RELIANCE.NS',
            company_name='Reliance Industries',
            learning_mode='guided',
            analysis_status='complete'
        )
        previous.analysis_snapshot = 'null'
        db.session.add(previous)
        db.session.commit()

    with authenticated_client.session_transaction() as sess:
        sess['user_id'] = user_id

    payload = {
        'status': 'success',
        'ticker': 'RELIANCE.NS',
        'analysis_timestamp': '2026-03-30T12:00:00Z',
        'company_name': 'Reliance Industries',
        'learning_mode': 'guided',
        'analysis_status': 'complete',
        'analysis_types': ['fundamental', 'technical'],
        'fundamental_analysis': {'metric_results': [], 'summary': {}},
        'technical_analysis': {'metric_results': [], 'summary': {}},
        'signal_alignment': {'alignment_classification': 'technical_led', 'dominant_signals': [], 'conflicting_signals': []},
    }

    monkeypatch.setattr('app.tasks.run_analysis_task.delay', lambda *args, **kwargs: DummyTaskProgress(payload))
    monkeypatch.setattr('app.tasks.run_analysis_task.apply', lambda *args, **kwargs: DummyTaskProgress(payload))
    monkeypatch.setattr('app.tasks.run_analysis_task.run', lambda *args, **kwargs: payload)

    resp = authenticated_client.post('/run-analysis', data={
        'stock_ticker': 'RELIANCE.NS',
        'analysis_types': ['fundamental', 'technical'],
        'learning_mode': 'guided'
    })

    assert resp.status_code in (200, 202)
    data = json.loads(resp.data.decode()) if resp.data else {}
    assert data.get('ticker') == 'RELIANCE.NS'
