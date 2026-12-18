# 🧠 Parth Sharma — AI Twin

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini_3.1_Flash_Lite-4285F4?style=for-the-badge&logo=google&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white)
![Pushover](https://img.shields.io/badge/Pushover-Real--Time_Alerts-249DF1?style=for-the-badge)

An interactive, full-stack **Agentic AI Digital Twin** representing **Parth Sharma** (B.Tech CSE undergraduate at PEC Chandigarh). Built with **FastAPI**, **Google Gemini**, **LLM Function Calling**, **PDF-grounded RAG**, and a custom **dark-mode Tailwind CSS** web interface—complete with real-time **Pushover** mobile notifications whenever a visitor asks an unknown question or wants to get in touch.

---

## ✨ Key Features

- **📄 PDF-Grounded Knowledge (RAG):** Extracts verified personal, academic, and technical profile data from a local PDF (`pypdf`) and grounds the model to prevent hallucinations.
- **🛠️ Autonomous Tool Calling (`OpenAI_tools`):**
  - `tool1_for_unknown_data`: Detects questions outside the current profile data and pushes an instant alert to Parth so the knowledge base can be updated.
  - `tool2_for_contacting_with`: Captures visitor contact details (`name`, `email`, `notes`) and dispatches a real-time notification via Pushover.
- **🎙️ Strict Persona & Tone Control:** Accepts queries in any language and consistently replies in formal, articulate English.
- **🎨 Custom Dark-Mode Web UI:** Responsive portfolio-style chat interface featuring a collapsible profile sidebar, skill badges, one-click quick prompts, multi-turn conversation memory, typing indicators, and chat reset.
- **⚡ FastAPI Backend:** Clean REST API (`POST /api/chat`) bridging the frontend with the multi-step tool-calling agent loop.

---

## 🏗️ Architecture

```text
User (Browser UI - code.html)
        │
        │  POST /api/chat { message, history }
        ▼
FastAPI Server (server.py)
        │
        ▼
Agentic Chat Loop (content.py)
 ├── Loads Profile Data (data/Parth Profile Data.pdf)
 ├── Calls Gemini 3.1 Flash Lite (OpenAI-compatible endpoint)
 └── Executes Tool Calls (OpenAI_tools)
       ├── tool1_for_unknown_data ──► Pushover API (Mobile Alert)
       └── tool2_for_contacting_with ──► Pushover API (Contact Alert)
```

---

## 🛠️ Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Backend** | Python, FastAPI, Uvicorn, Pydantic |
| **AI & Agent Logic** | Google Gemini (`gemini-3.1-flash-lite`), OpenAI Python SDK (Function Calling) |
| **Document Parsing** | `pypdf` (`PdfReader`) |
| **Notifications** | Pushover REST API, `requests` |
| **Frontend** | HTML5, Tailwind CSS, Vanilla JavaScript, Material Symbols, Inter Font |
| **Configuration** | `python-dotenv` |

---

## 📂 Project Structure

```text
.
├── server.py                  # FastAPI server serving the UI and /api/chat endpoint
├── content.py                 # PDF extraction, system prompt, OpenAI_tools & agent loop
├── code.html                  # Custom responsive dark-mode chat interface
├── .gitignore                 # Excludes .env, .venv/, .idea/, and private profile PDF
├── data/
│   └── Parth Profile Data.pdf # Local profile PDF (gitignored for privacy)
└── .env                       # Local environment variables (gitignored)
```

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>
```

### 2. Create & Activate a Virtual Environment
```bash
python -m venv .venv
```
- **Windows (PowerShell):**
  ```powershell
  .\.venv\Scripts\Activate.ps1
  ```
- **macOS / Linux:**
  ```bash
  source .venv/bin/activate
  ```

### 3. Install Dependencies
```bash
pip install fastapi uvicorn openai pypdf python-dotenv requests
```

### 4. Configure Environment Variables
Create a `.env` file in the project root directory and add your credentials:

```env
GEMINI_API_KEY=your_gemini_api_key_here
PUSHOVER_USER=your_pushover_user_key_here
PUSHOVER_TOKEN=your_pushover_api_token_here
```

### 5. Add Profile Data
Place your profile PDF inside a `data/` folder:
```text
data/Parth Profile Data.pdf
```

### 6. Run the Application
```bash
uvicorn server:app --reload --port 8001
```
Open your browser and visit: **`http://127.0.0.1:8001`**

---

## 🔌 API Reference

### `GET /`
Serves the interactive frontend (`code.html`).

### `POST /api/chat`
Processes a user message with conversation history and returns the AI Twin's response (triggering Pushover tool calls automatically when needed).

**Request Body:**
```json
{
  "message": "What are Parth's core technical interests?",
  "history": [
    { "role": "user", "content": "Hello" },
    { "role": "assistant", "content": "Good day. How may I assist you?" }
  ]
}
```

**Response:**
```json
{
  "reply": "My academic and engineering focus centers on C++, Data Structures & Algorithms, Competitive Programming, Agentic AI, and mathematical probability."
}
```

---

## 👤 Author

**Parth Sharma**  
B.Tech Computer Science & Engineering — Punjab Engineering College (PEC), Chandigarh  
*Interests: C++ • DSA • Competitive Programming • Agentic AI • Mathematical & Algorithmic Problem Solving*