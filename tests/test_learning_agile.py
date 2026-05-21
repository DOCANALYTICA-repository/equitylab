import json
from app.extensions import db
from app.models.micro_learning import MicroModule, UserMicroProgress
from app.models.agile_learning import LearningSprint, SprintBacklogItem
from app.models import User

def test_agile_endpoints_flow(authenticated_client):
    # 1. Fetch available modules
    resp = authenticated_client.get('/api/agile/modules')
    assert resp.status_code == 200
    data = json.loads(resp.data.decode())
    assert 'modules' in data
    assert len(data['modules']) > 0
    
    # Assert module status defaults to 'to_do'
    first_module = data['modules'][0]
    assert first_module['status'] == 'to_do'
    assert first_module['is_completed'] is False

    # 2. Query active sprint (should be inactive)
    resp = authenticated_client.get('/api/agile/sprint/active')
    assert resp.status_code == 200
    data = json.loads(resp.data.decode())
    assert data['active'] is False

    # 3. Try to start a sprint with invalid payload
    resp = authenticated_client.post('/api/agile/sprint/start', json={
        'sprint_goal': '',
        'duration_days': 3,
        'backlog_module_ids': []
    })
    assert resp.status_code == 400

    # Start a valid sprint with the first module 'fund_roe'
    resp = authenticated_client.post('/api/agile/sprint/start', json={
        'sprint_goal': 'Master Leverage and Solvency',
        'duration_days': 3,
        'backlog_module_ids': ['fund_roe']
    })
    assert resp.status_code == 200
    data = json.loads(resp.data.decode())
    assert data['success'] is True
    assert 'sprint_id' in data
    
    sprint_id = data['sprint_id']

    # 4. Query active sprint again (should be active now)
    resp = authenticated_client.get('/api/agile/sprint/active')
    assert resp.status_code == 200
    data = json.loads(resp.data.decode())
    assert data['active'] is True
    assert data['sprint_id'] == sprint_id
    assert data['sprint_goal'] == 'Master Leverage and Solvency'
    assert len(data['backlog']) == 1
    
    backlog_item = data['backlog'][0]
    assert backlog_item['module_id'] == 'fund_roe'
    assert backlog_item['status'] == 'to_do'
    
    backlog_item_id = backlog_item['id']

    # 5. Shift Kanban Card to 'in_progress'
    resp = authenticated_client.post('/api/agile/kanban/move', json={
        'backlog_item_id': backlog_item_id,
        'status': 'in_progress'
    })
    assert resp.status_code == 200
    data = json.loads(resp.data.decode())
    assert data['success'] is True
    assert data['status'] == 'in_progress'

    # Check stats (user has 0 XP, level 1, and no badges yet)
    resp = authenticated_client.get('/api/agile/stats')
    assert resp.status_code == 200
    stats = json.loads(resp.data.decode())
    assert stats['xp'] == 0
    assert stats['level'] == 1
    assert len(stats['badges']) == 0

    # 6. Complete the card (shift to 'done')
    resp = authenticated_client.post('/api/agile/kanban/move', json={
        'backlog_item_id': backlog_item_id,
        'status': 'done'
    })
    assert resp.status_code == 200
    data = json.loads(resp.data.decode())
    assert data['success'] is True
    assert data['status'] == 'done'
    assert data['sprint_completed'] is True  # Sprint completes when all items are done
    assert data['sprint_just_completed'] is True
    assert data['xp_gained'] == 10  # fund_roe difficulty points is 10
    
    # 7. Check stats again (user got XP)
    resp = authenticated_client.get('/api/agile/stats')
    assert resp.status_code == 200
    stats = json.loads(resp.data.decode())
    assert stats['xp'] == 10
    assert stats['level'] == 1
    assert len(stats['commits_grid']) == 28
