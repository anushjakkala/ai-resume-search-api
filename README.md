# Resume Search API

AI-powered Resume Search API built using FastAPI, MongoDB, LangChain, and Groq.

## Features

- Natural language resume search
- LLM-based query understanding
- Skill expansion and synonym handling
- Job title normalization
- MongoDB query generation
- Resume ranking and scoring
- Pagination
- Sorting
- Debug mode
- Production-grade architecture

---

## Tech Stack

- Python 3.11+
- FastAPI
- MongoDB
- PyMongo
- LangChain
- Groq LLM
- Pydantic

---

## Project Structure

app/

├── api/

├── builders/

├── core/

├── domain/

├── models/

├── prompts/

├── repositories/

├── services/

└── utils/

---

## API Endpoint

POST

/api/v1/search

### Request

```json
{
  "query": "Lead Data Engineer Hadoop",
  "pageNumber": 0,
  "pageSize": 5,
  "debug": true
}
```

### Response

```json
{
  "data": {
    "pageNumber": 0,
    "pageSize": 5,
    "totalCount": 2,
    "resumes": []
  }
}
```

---

## Environment Variables

Create a `.env` file.

```env
MONGO_URI=
DATABASE_NAME=
COLLECTION_NAME=

GROQ_API_KEY=
MODEL_NAME=
```

---

## Run Application

```bash
uvicorn app.main:app --reload
```

---

## Create Mongo Indexes

```bash
python -m app.core.create_indexes
```

---

## Health Check

```bash
GET /
```

Response:

```json
{
  "api": "up",
  "mongodb": "up",
  "version": "1.0.0"
}
```

---

## Architecture

User Query

↓

LLM Intent Parsing

↓

Term Expansion

↓

Mongo Query Builder

↓

MongoDB Search

↓

Resume Ranking

↓

API Response

---

## Future Improvements

- Unit Tests
- Docker
- CI/CD
- Atlas Search
- Redis Caching
- Semantic Vector Search
