# ⚡ DOIT AI

**Your Personal AI Execution Assistant**

DOIT AI is an AI-powered productivity assistant designed to help users overcome procrastination and accomplish everyday tasks through natural-language interaction.

The project uses Sarvam AI's language model to understand user requests and provide actionable guidance.

## 🚀 Day 1: Initial Setup

The first development milestone focuses on establishing communication between the React frontend, Python backend, and Sarvam 105B.

### Current Features

- Conversational interface for interacting with DOIT AI.
- Natural-language understanding using Sarvam 105B.
- FastAPI backend for handling frontend requests.
- React frontend for user interaction.
- Environment-based API key management.

### Tech Stack

| Technology | Purpose |
|---|---|
| React | Frontend |
| Vite | Frontend development server |
| Python | Backend |
| FastAPI | REST API |
| Sarvam 105B | AI reasoning and responses |
| Sarvam AI Python SDK | API integration |
| Python Dotenv | Environment configuration |

## 📁 Project Structure

```text
doit-ai/
│
├── backend/
│   └── app/
│       ├── __init__.py
│       └── main.py
│
├── frontend/
│   ├── src/
│   ├── package.json
│   └── package-lock.json
│
├── .env
├── .gitignore
├── README.md
└── requirements.txt
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or above
- Node.js and npm
- Sarvam AI API key

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd doit-ai
```

### 2. Configure Python backend

Create a virtual environment:

```bash
python -m venv backend/venv
```

Activate it on Windows:

```powershell
backend\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file in the project root.

```env
SARVAM_API_KEY=your_api_key_here
```

Never commit your `.env` file to GitHub.

### 4. Start the backend

From the project root:

```bash
uvicorn app.main:app --app-dir backend --reload
```

Backend URL:

`http://127.0.0.1:8000`

API documentation:

`http://127.0.0.1:8000/docs`

### 5. Start the frontend

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend URL:

`http://localhost:5173`

## 🔄 Application Workflow

1. User enters a message through the React interface.
2. React sends the message to the FastAPI backend.
3. FastAPI forwards the request to Sarvam 105B.
4. Sarvam processes the request and generates a response.
5. FastAPI returns the response to React.
6. React displays the response to the user.

## 🛠️ Development Roadmap

| Milestone | Planned Features |
|---|---|
| Day 1 | React, FastAPI and Sarvam 105B integration |
| Day 2 | Agent reasoning, tool calling and task creation |
| Day 3 | Database integration and task execution |
| Day 4 | Saaras speech recognition and Bulbul voice responses |
| Day 5 | Proactive reminders, testing and deployment |

## 🔐 Security

- API credentials are stored in environment variables.
- The `.env` file is excluded from version control.
- Sarvam API calls are handled by the backend.

## 📌 Project Status

**Day 1: Initial development**

The basic conversational application is being developed. Task execution, persistent storage, voice interaction and proactive reminders are planned for subsequent milestones.

---

Built with ❤️ using Sarvam AI.