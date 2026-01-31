# Project Constitution (Gemini)

## 1. Data Schemas

### Conversion Request (Input)
```json
{
  "seleniumCode": "string (The user's input code)",
  "language": "string (Detected or specified source language, default 'Java')",
  "targetLanguage": "string (The desired output language: 'TypeScript', 'Python', 'Java', 'C#', 'JavaScript')"
}
```

### Conversion Response (Output)
```json
{
  "playwrightCode": "string (The converted TypeScript code)",
  "explanation": "string (Optional: Brief summary of changes made for modernization)"
}
```

## 2. Behavioral Rules
- **Modernization**: Do not do a line-by-line translation. Refactor into Page Object Models (POM) where appropriate.
- **Best Practices**: Use `await expect()` assertions, remove explicit waits, and use meaningful locators.
- **Tone**: Professional, authoritative automation expert.
- **Skill Compliance**: ALWAYS use the logic defined in `[.agent/skills/converting-selenium-to-playwright/SKILL.md]` as the source of truth for conversion rules. The System Prompt sent to Ollama must mirror this skill's instructions.



## 3. Architectural Invariants
(To be defined in Phase 3)

## 4. Maintenance Log
| Date | Change | Reason |
|------|--------|--------|
|      |        |        |
