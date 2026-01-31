# Findings

## Research
- [ ] Verify Local Ollama connectivity (Default port: 11434)
- [ ] Determine best model for code conversion (e.g., codellama, mistral, qwen)

## Discoveries
### Project Goals
- **North Star**: Web App (Selenium Java -> Playwright TS).
- **Integration**: Local Ollama LLM.
- **Input**: Textbox paste or .txt file upload.
- **Output**: Textbox display + Download option (Multi-language support).
- **Style**: Modernize with Best Practices.
- **Skill Compliance**: Must use `converting-selenium-to-playwright` logic.

### Technical Environment
- **Ollama**: Reachable on port 11434.
- **Available Models**: `codellama:latest`, `llama3:latest`. We will use **`codellama:latest`**.
- **Constraints**: No `npm` or `pip` available. Must use Python Standard Library (`http.server`, `urllib`).

## Constraints
- **Local Environment**: Must rely on user's local resources (Ollama).
- **Dependency Free**: Backend must be pure Python standard library.
- **Browser Security**: Browsers may block direct calls to localhost:11434, so a Python proxy is required.


