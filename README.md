# AI Text Assistant

An AI-powered text processing application built with **Python, FastAPI, Streamlit, and Groq LLM**. It allows users to summarize, explain, and rewrite text using a Large Language Model (LLM), with custom input and output guardrails to improve application safety.

The application follows a modular architecture with a separate backend API, frontend interface, and automated test suite.

## Features

- **Text Summarization:** Generate concise summaries of lengthy text.
- **Text Explanation:** Explain complex topics in simple, beginner-friendly language.
- **Text Rewriting:** Rewrite text professionally while preserving its original meaning.
- **Input Guardrails:** Detect and block selected prompt-injection patterns before sending requests to the LLM.
- **PII Detection and Redaction:** Detect and redact common sensitive information, including email addresses and Indian mobile numbers.
- **Output Guardrails:** Check generated responses for certain credential-like patterns and block unsafe outputs.
- **REST API:** Backend developed using FastAPI.
- **Interactive UI:** User-friendly frontend developed using Streamlit.
- **Input Validation:** Validate user input and supported task types using Pydantic.
- **Automated Testing:** Test API endpoints and guardrail functionality using Pytest.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend REST API |
| Streamlit | Frontend user interface |
| Groq API | LLM inference |
| Pydantic | Request and response validation |
| Regex | PII detection and pattern matching |
| Pytest | Automated testing |
| HTTPX | HTTP requests and API testing |
| Python-dotenv / Pydantic Settings | Environment configuration |

## Project Architecture

```text
ai-text-assistant/
│
├── backend/
│   ├── __init__.py
│   ├── main.py
│   ├── schemas.py
│   ├── guardrails.py
│   ├── config.py
│   │
│   └── services/
│       ├── __init__.py
│       └── llm_service.py
│
├── frontend/
│   └── app.py
│
├── tests/
│   ├── __init__.py
│   ├── test_guardrails.py
│   └── test_api.py
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Application Workflow

The application processes requests through the following pipeline:

```text
             User
               |
               v
       Streamlit Frontend
               |
               v
        FastAPI Backend
               |
               v
       Pydantic Validation
               |
               v
        Input Guardrails
               |
          +----+----+
          |         |
        Block     Allowed
          |         |
          v         v
        Return    Groq LLM
        Response     |
                     v
              Generated Output
                     |
                     v
              Output Guardrails
                     |
                +----+----+
                |         |
              Block     Allowed
                |         |
                v         v
             Response  Final Answer
```

### How It Works

1. The user enters text and selects a task: summarize, explain, or rewrite.
2. Streamlit sends the request to the FastAPI `/chat` endpoint.
3. Pydantic validates the request, including text length and task type.
4. Input guardrails check for selected prompt-injection patterns and redact detected PII.
5. If the request passes the input checks, the processed text is sent to the Groq LLM.
6. The LLM generates a response based on the selected task.
7. Output guardrails inspect the generated response for selected credential patterns and sensitive information.
8. The application returns the final response or a blocked status to the frontend.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-text-assistant.git
```

Navigate to the project directory:

```bash
cd ai-text-assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv myvenv
```

Activate the environment.

**Windows PowerShell:**

```powershell
.\myvenv\Scripts\Activate.ps1
```

**Windows CMD:**

```cmd
myvenv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory.

Add the following configuration:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
MAX_INPUT_CHARS=5000
API_BASE_URL=http://127.0.0.1:8000
```

Replace `your_groq_api_key` with your actual Groq API key.

You can obtain an API key from:

https://console.groq.com/

**Important:** Never upload your actual `.env` file or API key to GitHub.

### 5. Run the FastAPI Backend

From the project root, execute:

```bash
uvicorn backend.main:app --reload
```

The backend will run at:

```text
http://127.0.0.1:8000
```

FastAPI Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

Health check endpoint:

```text
http://127.0.0.1:8000/health
```

### 6. Run the Streamlit Frontend

Open another terminal, activate the virtual environment, and execute:

```bash
streamlit run frontend/app.py
```

The frontend will be available at:

```text
http://localhost:8501
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check backend health |
| POST | `/chat` | Process text using the selected task |

### POST `/chat`

**Request Body:**

```json
{
    "text": "Artificial Intelligence is transforming industries.",
    "task": "explain"
}
```

Supported tasks:

- `summarize`
- `explain`
- `rewrite`

**Example Response:**

```json
{
    "answer": "Artificial Intelligence refers to machines performing tasks that normally require human intelligence.",
    "status": "success",
    "message": "Completed successfully."
}
```

A blocked request returns a response with:

```json
{
    "answer": "",
    "status": "blocked",
    "message": "The request was blocked by an input safety check."
}
```

## Guardrails Implementation

The project implements custom rule-based guardrails using Python regular expressions.

### Input Guardrails

- Detect selected prompt-injection phrases.
- Block requests containing matching injection patterns.
- Detect and redact email addresses.
- Detect and redact Indian mobile numbers.
- Detect Aadhaar-like numeric patterns.

### Output Guardrails

- Detect selected API-key-like patterns.
- Detect private-key header patterns.
- Block responses containing matching credential patterns.
- Redact detected email addresses and phone numbers.

**Note:** These are custom demonstration-level checks, not comprehensive security controls. Regex-based guardrails cannot guarantee detection of every prompt injection, secret, or instance of personal information. Do not treat them as a substitute for production-grade security and privacy controls.

## Running Tests

The project uses Pytest for automated testing.

Run all tests:

```bash
python -m pytest -v
```

Run guardrail tests only:

```bash
python -m pytest tests/test_guardrails.py -v
```

Run API tests only:

```bash
python -m pytest tests/test_api.py -v
```

### Test Coverage

The test suite checks:

- Health endpoint functionality.
- Empty text validation.
- Invalid task validation.
- Prompt-injection blocking before LLM execution.
- Input PII redaction.
- Successful text processing.
- Output credential-pattern blocking.
- Output PII redaction.

## Environment Variables

| Variable | Description |
|---|---|
| `GROQ_API_KEY` | API key for Groq |
| `GROQ_MODEL` | Groq model used for text generation |
| `MAX_INPUT_CHARS` | Maximum allowed input length |
| `API_BASE_URL` | FastAPI backend URL used by Streamlit |

## Future Improvements

- Add more comprehensive prompt-injection detection.
- Implement configurable guardrail policies.
- Add structured logging and request monitoring.
- Introduce rate limiting and authentication.
- Add conversation history and persistent storage.
- Add Docker and Docker Compose deployment.
- Deploy the application to a cloud platform.
- Improve automated test coverage with edge cases.

## Learning Outcomes

Through this project, I explored and implemented:

- Building REST APIs using FastAPI.
- Integrating Large Language Models through Groq.
- Creating interactive applications using Streamlit.
- Implementing input and output validation with Pydantic.
- Developing custom regex-based guardrails.
- Managing environment variables and API credentials.
- Writing unit tests and API tests using Pytest.
- Structuring a Python application using modular architecture.

## Author

**Harshvardhan Singh**

B.Tech – Electronics and Communication Engineering

Interested in Artificial Intelligence, Generative AI, and AI Application Development.

## License

This project is available for educational and learning purposes under the MIT License. Add a `LICENSE` file to the repository if you intend to distribute it under that license.
