# Selenium to Playwright Converter 🚀

A local, AI-powered web application that converts **Selenium** automation code (Java, Python, C#) into modern **Playwright** tests in your language of choice.

Built with **Python**, **Vanilla JS**, and **Local Ollama**.

---

## ✨ Features

- **🛡️ 100% Local & Private**: Runs entirely on your machine using Ollama. No code leaves your network.
- **🌍 Multi-Language Support**: 
    - **Input**: Auto-detects Selenium Java, Python, or C#.
    - **Output**: Generates Playwright in **TypeScript, JavaScript, Python, Java, or C#**.
- **🤖 Experienced AI Persona**: The conversion engine acts as an automation architect with 15+ years of experience, prioritizing Best Practices over literal translation.
- **⚡ Modernization**: Automatically refactors code into **Page Object Models (POM)**, replaces explicit waits with **Auto-waiting**, and uses **Smart Assertions**.
- **🔍 Smart Feedback**: Real-time status updates showing source-to-target language conversion details.
- **🎨 Premium UI**: A clean, dark-mode interface with Glassmorphism effects.

## 📸 Screenshots
*Real-time AI processing with smart feedback*
![Conversion in Progress](assets/preview_loading.png)

*Multi-language output with download options*
![Conversion Complete](assets/preview_result.png)


---

## 🛠️ Prerequisites

Before you begin, ensure you have the following installed:

1.  **Python 3.x**: [Download Python](https://www.python.org/downloads/)
    *   Verify installation: `python --version`
2.  **Ollama**: [Download Ollama](https://ollama.com/)
    *   Verify installation: `ollama --version`

---

## 📥 Installation

1.  **Clone the Repository**:
    ```bash
    git clone https://github.com/RavindraSHirandagi/SeleniumToPlaywrite_Converter.git
    cd SeleniumToPlaywrite_Converter
    ```

2.  **Setup the AI Model**:
    This project uses `codellama` for code conversion. Run the following command to download it:
    ```bash
    ollama pull codellama
    ```

## 🚀 How to Run

1.  **Start the App** (Auto-starts Ollama and the Server):
    ```bash
    python start_app.py
    ```

2.  **Open Browser**:
    Go to [http://localhost:8000](http://localhost:8000)

3.  **Convert Code**:
    *   Paste your Selenium code or Upload a file (`.java`, `.py`, `.txt`).
    *   **Select Target Language** (TS, JS, Python, Java, C#).
    *   Click **Convert**.
    *   Review and Download the result.

---

## 📂 Project Structure

```plaintext
.
├── start_app.py           # 🚀 Main entry point
├── gemini.md              # 🧠 Project Memory & Rules
├── tools/
│   ├── server.py          # 🐍 Python HTTP Server (Backend Proxy)
│   ├── index.html         # 🎨 Frontend Interface
│   ├── app.js             # ⚙️ Client-side Logic
│   └── style.css          # 💅 Styles
└── .agent/skills/
    └── converting-selenium-to-playwright/
        └── SKILL.md       # 🧠 The Brain (System Prompt & Logic)
```

## 🏗️ Architecture

This project follows the **B.L.A.S.T.** protocol:
1.  **Blueprint**: Logic defined in `gemini.md` and `task_plan.md`.
2.  **Link**: Connects to `localhost:11434` (Ollama) via Python proxy.
3.  **Architect**: Decoupled Backend (`server.py`) and Frontend. The Backend dynamically reads `SKILL.md` to ensure the LLM always follows the latest architectural rules without code changes.

## 📝 Troubleshooting

- **Ollama Error**: If the app fails to start Ollama, try running `ollama serve` manually in a separate terminal.
- **Model Not Found**: Ensure you have pulled the model defined in `tools/server.py` (default: `codellama`).
    - Fix: `ollama pull codellama`
