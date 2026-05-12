import json


def test_generate_quiz_rejects_invalid_topic(authenticated_client):
    resp = authenticated_client.post('/api/generate-quiz', json={
        'topic': 'macro',
        'difficulty': 'beginner'
    })

    assert resp.status_code == 400
    data = json.loads(resp.data.decode())
    assert data.get('error') == 'Invalid quiz topic'


def test_generate_quiz_accepts_valid_topic(monkeypatch, authenticated_client):
    from app.services.attribution.quiz_generator import QuizGenerator

    dummy_questions = [
        {
            'question': 'Q1',
            'options': ['A', 'B', 'C', 'D'],
            'correct_answer': 0,
            'explanation': 'Because.'
        }
        for _ in range(5)
    ]

    monkeypatch.setattr(QuizGenerator, 'generate_quiz', lambda self, topic, difficulty='beginner', context=None: dummy_questions)

    resp = authenticated_client.post('/api/generate-quiz', json={
        'topic': 'fundamental',
        'difficulty': 'beginner'
    })

    assert resp.status_code == 200
    data = json.loads(resp.data.decode())
    assert len(data.get('questions', [])) == 5


def test_submit_quiz_rejects_malformed_payload(authenticated_client):
    resp = authenticated_client.post('/api/submit-quiz-answer', json={
        'topic': 'fundamental',
        'question_index': 'not-a-number',
        'selected_answer': 1,
        'correct_answer': 1
    })

    assert resp.status_code == 400
    data = json.loads(resp.data.decode())
    assert data.get('success') is False
