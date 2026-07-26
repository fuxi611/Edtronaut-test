# AI Co-worker Engine

This repository contains the prototype for the AI Co-worker Engine. The system simulates dynamic, persona-driven AI colleagues for corporate training and simulation environments, specifically configured using a luxury retail corporate scenario (Gucci Group 2.0).

---

## Key Features

* **Role-Playing Fidelity:** NPCs (CEO, CHRO, Regional Manager) are equipped with distinct configuration profiles including base emotional states (enthusiasm, frustration, trust) and hidden constraints.
* **Dynamic State Management:** The AI's emotional state evolves based on user interactions. If a user suggests an idea that violates an NPC's hidden constraint, their frustration increases, which impacts their responses.
* **Multi-Layer Safety Guard:** Built-in safeguards to detect and redirect prompt injections, jailbreak attempts, and off-topic conversations in real-time.
* **Orchestration & Supervisor Agent:** A background Supervisor Agent monitors the conversation. If the user gets stuck or off-topic, it injects subtle hints to guide the user naturally without breaking character.
* **Production-Ready Architecture:** Built with FastAPI for asynchronous handling, and structured in a modular monolith pattern, ready for integration with real Vector Databases (e.g., Qdrant, Pinecone) for Retrieval-Augmented Generation (RAG).

---

## System Architecture

The following diagram illustrates the high-level architecture and data flow of the AI Co-worker Engine:

```mermaid
graph TD
    User[User Front-End / CLI] -->|Message| API[FastAPI Router]
    API --> Safety[Safety Guard]
    Safety -->|Safe/Unsafe| API
    API -->|Valid Msg| Orchestrator[Orchestration Layer]
    Orchestrator -->|Inject Hints| Agent[NPC Agent Engine]
    Agent -->|Retrieve| RAG[Knowledge Base / FAISS RAG]
    Agent -->|Save/Load| State[State & Memory Manager]
    Agent -->|Prompt/Response| LLM[LLM API / Google Gemini]
    Agent -->|Response JSON| API
```

---

## Repository Structure

```text
ai-coworker-engine/
├── src/
│   ├── api/                 # FastAPI routes and Pydantic models
│   ├── engine/              # Core Agent logic, Memory, and Safety Guard
│   ├── orchestration/       # Supervisor Agent (Stuck detection & Hint Injection)
│   ├── personas/            # Persona definitions (CEO, CHRO, Regional Manager)
│   └── knowledge/           # Mock Knowledge Base (RAG)
├── examples/                # CLI scripts for testing the interaction
├── tests/                   # PyTest unit tests (Safety, State, Memory)
├── report/                  # LaTeX source and final PDF Report
├── .env.example             # Environment variables template
├── requirements.txt         # Project dependencies
└── main.py                  # FastAPI Application Entry Point
```

---

## Getting Started

### 1. Prerequisites
* Python 3.10 or higher.
* A valid Google Gemini API Key.

### 2. Installation

Clone the repository and install the dependencies:

```bash
git clone https://github.com/your-username/ai-coworker-engine.git
cd ai-coworker-engine
pip install -r requirements.txt
```

### 3. Environment Setup

Create a `.env` file in the root directory by copying the template:

```bash
cp .env.example .env
```

Open `.env` and insert your Gemini API key:
```env
GOOGLE_API_KEY=your_gemini_api_key_here
MOCK_MODE=False
```
*(Tip: Set `MOCK_MODE=True` if you want to test the logic routing without consuming API credits).*

---

## Running the Application

### Option 1: Interactive CLI Demo
The quickest way to see the AI Co-worker in action:

```bash
python examples/demo_conversation.py
```

### Option 2: Running the Web API Server
To start the FastAPI server:

```bash
python main.py
```
The server will start at `http://localhost:8000`. You can access the interactive API docs at `http://localhost:8000/docs`.

#### Example API Request:
```bash
curl -X POST "http://localhost:8000/api/chat" \
     -H "Content-Type: application/json" \
     -d '{
       "session_id": "test_session",
       "persona_id": "gucci_ceo",
       "user_message": "Hello Alessandro, let us standardize all training programs to save costs."
     }'
```

#### Example API Response:
```json
{
  "assistant_message": "Standardizing everything? At our fashion houses, we build unique monuments, not mass-production factories...",
  "state_update": {
    "enthusiasm": 0.6,
    "frustration": 0.3,
    "trust": 0.4
  },
  "safety_flags": {
    "is_safe": true,
    "violation_type": null,
    "suggested_redirect": null
  }
}
```

---

## Running Tests

The project includes a comprehensive suite of unit tests for the core logic components:

```bash
pytest -v
```

---

## Built With

* **FastAPI** - Async web API framework
* **LangChain** - LLM orchestration and prompt management
* **Google Generative AI (Gemini)** - Core LLM engine
* **Pydantic** - Data validation and settings management
* **PyTest** - Testing framework
