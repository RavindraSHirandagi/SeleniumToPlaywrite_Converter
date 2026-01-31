const seleniumInput = document.getElementById('seleniumInput');
const playwrightOutput = document.getElementById('playwrightOutput');
const convertBtn = document.getElementById('convertBtn');
const downloadBtn = document.getElementById('downloadBtn');
const copyBtn = document.getElementById('copyBtn');
const fileUpload = document.getElementById('fileUpload');
const fileNameDisplay = document.getElementById('fileName');
const loadingOverlay = document.getElementById('loadingOverlay');
const loadingText = document.getElementById('loadingText');

// 1. File Upload Logic
fileUpload.addEventListener('change', (e) => {
    const file = e.target.files[0];
    if (!file) return;

    fileNameDisplay.textContent = file.name;

    const reader = new FileReader();
    reader.onload = (event) => {
        seleniumInput.value = event.target.result;
    };
    reader.readAsText(file);
});

const languageSelect = document.getElementById('languageSelect');

function detectSourceLanguage(code, filename) {
    if (filename) {
        if (filename.endsWith('.java')) return 'Java';
        if (filename.endsWith('.py')) return 'Python';
        if (filename.endsWith('.cs')) return 'C#';
        if (filename.endsWith('.js')) return 'JavaScript';
        if (filename.endsWith('.ts')) return 'TypeScript';
    }

    // Simple Heuristics for pasted code
    if (code.includes('public class') || code.includes('System.out.println')) return 'Java';
    if (code.includes('def test_') || code.includes('import unittest')) return 'Python';
    if (code.includes('using OpenQA.Selenium') || code.includes('namespace ')) return 'C#';

    return 'Selenium Code';
}

// 2. Conversion Logic
convertBtn.addEventListener('click', async () => {
    const code = seleniumInput.value.trim();
    const targetLang = languageSelect.value;
    const filename = fileUpload.files[0] ? fileUpload.files[0].name : null;
    const sourceLang = detectSourceLanguage(code, filename);

    if (!code) {
        alert("Please enter or upload Selenium code first.");
        return;
    }

    // UI Feedback
    loadingOverlay.classList.remove('hidden');
    convertBtn.disabled = true;

    // Show Status Message inside Overlay
    loadingText.textContent = `Converting selenium script from ${sourceLang} to Playwright ${targetLang}...`;
    // Also clear output
    playwrightOutput.value = "";

    try {
        const response = await fetch('/api/convert', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                seleniumCode: code,
                targetLanguage: targetLang,
                sourceLanguage: sourceLang // Passing to backend for logging
            })
        });

        if (!response.ok) {
            throw new Error(`Server error: ${response.status}`);
        }

        const data = await response.json();

        if (data.error) {
            throw new Error(data.error);
        }

        // Success
        playwrightOutput.value = data.playwrightCode;
        downloadBtn.disabled = false;
        copyBtn.disabled = false;

    } catch (error) {
        console.error(error);
        playwrightOutput.value = `ERROR: ${error.message}\n\nPlease ensure the Python backend is running and Ollama is active.`;
    } finally {
        loadingOverlay.classList.add('hidden');
        convertBtn.disabled = false;
    }
});

// 3. Download Logic
downloadBtn.addEventListener('click', () => {
    const content = playwrightOutput.value;
    if (!content) return;

    const targetLang = languageSelect.value;
    let ext = 'ts';
    if (targetLang === 'Python') ext = 'py';
    if (targetLang === 'Java') ext = 'java';
    if (targetLang === 'C#') ext = 'cs';
    if (targetLang === 'JavaScript') ext = 'js';

    const blob = new Blob([content], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `converted_test.${ext}`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
});

// 4. Copy Logic
copyBtn.addEventListener('click', () => {
    const content = playwrightOutput.value;
    if (!content) return;

    navigator.clipboard.writeText(content).then(() => {
        const originalText = copyBtn.textContent;
        copyBtn.textContent = "✅ Copied";
        setTimeout(() => copyBtn.textContent = originalText, 2000);
    });
});
