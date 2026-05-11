# Internal API Contracts

This document defines the JSON request/response boundaries for EquityLab's internal API routes. These endpoints support the async analysis pipeline, user progress tracking, and generative learning features.

## 1. Analysis Pipeline Tasks
**Endpoint:** `GET /api/task-status/<task_id>`  
**Description:** Polls Celery for the real-time status of a background analysis task.

**Response (Pending):**
```json
{
  "state": "PENDING",
  "message": "Queued for processing...",
  "current": 0,
  "total": 1
}
```

**Response (Progress/Success):**
```json
{
  "state": "SUCCESS",
  "message": "Analysis complete!",
  "current": 5,
  "total": 5,
  "result": {
    "status": "success",
    "ticker": "RELIANCE.NS",
    "analysis_types": ["fundamental", "technical", "industry"],
    "fundamental_analysis": { /* ... */ },
    "technical_analysis": { /* ... */ },
    "industry_context": { /* ... */ }
  }
}
```

## 2. User Progress & Learning
**Endpoint:** `GET /api/user-stats`  
**Description:** Retrieves learning progress metrics for the currently authenticated user.

**Response:**
```json
{
  "user_id": "username123",
  "stats": {
    "analyses_run": 5,
    "sections_visited": ["fundamental", "technical", "industry"],
    "quiz_attempts": 3,
    "quiz_accuracy": 66.7
  }
}
```

**Endpoint:** `POST /api/track-section`  
**Description:** Logs that a user has expanded/read a specific learning section in the UI.

**Request:**
```json
{
  "section": "technical_momentum"
}
```

**Response:**
```json
{
  "status": "success"
}
```

**Endpoint:** `POST /api/submit-quiz`  
**Description:** Submits a static quiz answer and logs the attempt for the user.

**Request:**
```json
{
  "section": "fundamental",
  "question_id": "roe_interpretation",
  "answer": "b",
  "correct": "b"
}
```

**Response:**
```json
{
  "is_correct": true,
  "total_attempts": 4,
  "accuracy": 75.0
}
```

## 3. Generative UI (Quizzes)
**Endpoint:** `POST /api/generate-quiz`  
**Description:** Streams a dynamically generated LLM quiz question based on context. Returns `text/event-stream`.

**Endpoint:** `POST /api/submit-quiz-answer`  
**Description:** Submits an answer to a generative quiz for LLM evaluation.

**Request:**
```json
{
  "questionId": "q123",
  "selectedOptionId": "b"
}
```

**Response:**
```json
{
  "success": true,
  "correct": true,
  "explanation": "You correctly identified that higher capital intensity typically depresses ROE.",
  "new_accuracy": 80.0
}
```

## 4. User Preferences
**Endpoint:** `POST /api/update-theme`  
**Description:** Saves the user's UI theme selection to the database.

**Request:**
```json
{
  "theme": "dark"
}
```

**Response:**
```json
{
  "success": true,
  "theme": "dark"
}
```
