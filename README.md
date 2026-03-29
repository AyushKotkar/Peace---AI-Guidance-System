# 🪷 Bhagavad Gita for Modern Problems — AI Guidance System

**Bhagavad Gita for Modern Problems** is a production-grade, full-stack AI application providing ancient structural guidance to modern-day struggles. Powered by a highly optimized **RAG (Retrieval-Augmented Generation)** pipeline, **Gemini 3 Flash Preview**, **Qdrant**, and a beautiful **Next.js frontend**.

This repository is designed to be an enterprise-ready showcase of modern AI integrations featuring explicit routing, safety-layer evaluations, and forced structured outputs.

---

## 🏗️ System Architecture

```
User Query (Frontend)
        │
        ▼
┌─────────────────────────────────────────────────────────┐
│                  FASTAPI BACKEND                        │
│  Request → SafetyCheck → Classifier → Retriever         │
└───────────────────┬────────────────────┬────────────────┘
                    │                    │
                    ▼                    ▼
          ┌─────────────────┐  ┌──────────────────┐
          │   Qdrant (DB)   │  │   MongoDB (Opt)  │
          │ Semantic Vectors│  │  Archived Data   │
          └────────┬────────┘  └────────┬─────────┘
                   │                    │
                   └──────────┬─────────┘
                              ▼
              ┌───────────────────────────────┐
              │     AGENTIC RAG PIPELINE      │
              │                               │
              │  ┌─────────────────────────┐  │
              │  │   Gemini 3 Flash Agent  │  │
              │  └──────────┬──────────────┘  │
              │             │ uses            │
              │  ┌──────────▼──────────────┐  │
              │  │  • prompt_builder       │  │
              │  │  • context_weaver       │  │
              │  │  • strict_json_parser   │  │
              │  └─────────────────────────┘  │
              └───────────────────────────────┘
                              │
                              ▼
              ┌───────────────────────────────┐
              │   NEXT.JS FRONTEND            │
              │  React + Tailwind CSS GUI     │
              └───────────────────────────────┘
                              │
                    ┌─────────┴──────────┐
                    ▼                    ▼
            ┌──────────────┐   ┌──────────────────┐
            │ Operating UI │   │   API Endpoints  │
            └──────────────┘   └──────────────────┘
```

### Components

| Component | Role | Technology |
|---|---|---|
| Safety Layer | Intercepts sensitive/harmful queries | Custom Rule Engine |
| Classifier | Emotion / Theme categorization | Gemini API / Fallbacks |
| Hybrid Retriever| Vector similarity + metadata search | Qdrant + SentenceTransformers|
| Prompt Engine | Context weaving and constraints | Custom Python templating |
| GenAI Agent | Generates structured spiritual advice | Gemini 3 Flash Preview |
| Storage | Embeddings + Metadata schema | Qdrant |
| API Layer | Async backend orchestration | FastAPI |
| Web Interface | Responsive, dark-mode GUI | Next.js + Tailwind v4 |

---

## 📁 Project Structure

```
gita-modern-problems/
├── backend/
│   ├── data/            # Source scriptures (gita.json)
│   ├── models/          # Pydantic schemas for structured LLM I/O
│   ├── routes/          # FastAPI endpoints (ask, decision, daily, reflection)
│   ├── scripts/         # init_db.py (vector db ingestion)
│   ├── services/        # safety_check, classifier, retriever, prompt_builder
│   ├── .env             # Environment variables
│   ├── main.py          # FastAPI application entry point
│   └── requirements.txt
├── frontend/
│   ├── public/          # Static assets
│   ├── src/             # Next.js app, components, hooks
│   ├── package.json
│   ├── eslint.config.mjs
│   └── tsconfig.json
├── docker-compose.yml   # Qdrant & MongoDB infrastructure
└── README.md
```

---

## ⚡ Quick Start

### Prerequisites

- Python 3.10+
- Node.js (v18+) & npm
- Docker + Docker Compose
- Google Gemini API Key

### 1. Clone & Configure

```bash
# Navigate to project
cd "d:\peace\gita-modern-problems"

# Configure backend environment
echo "GEMINI_API_KEY=your_gemini_key_here" > backend/.env
```

### 2. Start Infrastructure

```bash
# Start Qdrant (+ MongoDB) via Docker
docker-compose up -d
```

### 3. Initialize Backend & Dependencies

```bash
cd backend
python -m venv venv
# Windows: .\venv\Scripts\activate
# Mac/Linux: source venv/bin/activate

pip install -r requirements.txt
```

### 4. Ingest Scriptures (Vector DB)

```bash
# Converts data/gita.json to dense vectors and upserts to Qdrant
python scripts/init_db.py
```

### 5. Start the Services

**Terminal 1: FastAPI Backend**
```bash
cd backend
uvicorn main:app --port 8000 --reload
```

**Terminal 2: Next.js Frontend**
```bash
cd frontend
npm install
npm run dev
# Visit http://localhost:3000
```

---

## 💻 Operating Modes

Support for 4 independent psychological contexts mapping to the Backend Prompt Engine:

| Mode | Description |
|---|---|
| **Free Chat** | Supportive ear for unstructured emotional dumping. Maps feeling to ancient context. |
| **Decision Engine**| Input two conflicting paths. Evaluates choices emphasizing *Dharma* (Duty). |
| **Reflection Tool**| Socratic querying. Returns introspective questions instead of direct advice. |
| **Daily Guidance** | Zero-parameter request fetching an inspiring, random contextual verse. |

---

## 🌐 API Endpoints

All backend routes are prefixed with `/api/` and expect JSON payloads.

| Method | Path | Description |
|---|---|---|
| `POST` | `/api/ask` | Free chat. Returns structured verse, meaning, story, and actions. |
| `POST` | `/api/decision` | Decision Engine. Evaluates two paths based on scriptural duty. |
| `POST` | `/api/daily` | Daily Guidance. Instant random contextual verse. |
| `POST` | `/api/reflection` | Returns introspective questions based on the problem state instead of direct advice. |

### Example API Usage

```bash
# 1. Ask a question (Free Chat)
curl -X POST http://localhost:8000/api/ask \
  -H "Content-Type: application/json" \
  -d '{"problem": "I am feeling extremely burned out from my corporate job.", "mode": "Free Chat"}'
```

**Response Contract (`ResponseBlock`):**
```json
{
  "teaching": "Chapter 2, Verse 47: You have a right to perform your prescribed duty...",
  "meaning": "Do not attach yourself to the corporate rewards or failures, focus on the work itself.",
  "story": "A modern parable connecting your burnout to an analogy...",
  "connection": "Direct psychological bridge between the user problem and the verse...",
  "actionable_steps": [
    "Step 1 to detach...",
    "Step 2 to prioritize health..."
  ]
}
```

---

## 🧪 Sample Queries

After starting the system, try these queries in **Free Chat** or **Decision Engine** modes:

```
I am feeling extremely burned out from my corporate job.
I have to choose between a secure job I hate, and a risky startup I love.
How do I deal with the loss of a close friend?
I feel like I'm falling behind everyone else in life.
I am overwhelmed with my daily responsibilities.
```

---

## 🐳 Full Docker Deployment

```bash
# Spins up the infrastructure containers in background
docker-compose up -d
```

This starts:
- **Qdrant** on port `6333`
- **MongoDB** on port `27017`

*(The frontend and backend run locally by default but connect to these containers for data).*

---

## ⚙️ Design Decisions

### Why RAG Instead of Standard GenAI?
- **Zero Hallucination Quoting**: An ungrounded model will frequently hallucinate fake verses or conflate texts. We inject exact translations from verified proprietary JSON.
- **Context Window Efficiency**: Instead of sending massive documents, we only inject Top-3 highest cosine-similarity vectors that specifically match themes (e.g. `fear`, `duty`).
- **Traceability**: The API can always mathematically prove exactly *why* a certain text was recommended based on vector distance mapping.

### Orchestration over Simple Prompting
- **Safety Interception**: Detects sensitive topics (self-harm, medical) and bypasses LLM completely for safety.
- **Classification Routing**: Explicit emotion categorization before retrieval enforces much stronger semantic hit-rates in Qdrant.
- **Schema Enforcement**: Gemini is forced to generate an exact typed JSON blob matching Pydantic schemas (`ResponseBlock`) before hitting the Next.js frontend, ensuring zero client-side parsing failures.
