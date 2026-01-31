# System Design & Architecture (SOP)

## 1. Overview
A single-page web application (SPA) backed by a Python standard-library server. The system converts Selenium code to Playwright code using a local Ollama LLM, ensuring adherence to strict architectural rules.

## 2. Components

### A. Frontend (UI)
- **Technology**: Vanilla HTML, CSS, JS. No frameworks or npm dependencies.
- **Features**:
    - **Header**: Branding "Selenium to Playwright Converter".
    - **Input Zone**:
        - Textarea for Code.
        - File Upload Button (reads .txt/.java/.py files client-side).
    - **Action Zone**:
        - "Convert" Button.
        - **Target Language Dropdown** (TS, JS, Python, Java, C#).
    - **Output Zone**:
        - Textarea for Result.
        - "Download" Button.
- **Styling**: "Premium" aesthetic using CSS Variables, dark mode, glassmorphism.

### B. Backend (Python Proxy)
- **Technology**: Python `http.server`.
- **Role**:
    - Serve static files (`index.html`, etc.).
    - Handle `POST /api/convert`.
- **Logic**:
    1.  Read `.agent/skills/converting-selenium-to-playwright/SKILL.md` to load the *System Prompt*.
    2.  Construct a prompt using the System Prompt + User Code.
    3.  Call local Ollama (`http://localhost:11434/api/generate`).
    4.  Stream or return the response to the Frontend.

## 3. Data Flow
1.  **User** uploads/pastes code -> Browser.
2.  **Browser** POSTs JSON to `http://localhost:8000/api/convert`.
3.  **Python Server**:
    -   Reads `SKILL.md`.
    -   POSTs to `Ollama`.
4.  **Ollama** processes and returns JSON.
5.  **Python Server** returns JSON to Browser.
6.  **Browser** displays result.

## 4. The "Skill Compliance" Rule
The Python backend **MUST** read the content of `.agent/skills/converting-selenium-to-playwright/SKILL.md` dynamically on every request (or cache it) and use it as the `system` parameter in the Ollama API call. This ensures that updates to the Skill file immediately reflect in the app's behavior without code changes.
