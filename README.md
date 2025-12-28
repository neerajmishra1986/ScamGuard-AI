# ScamGuard-AI

A lightweight toolkit to detect and explain scam content in text (and optionally short audio / image attachments). ScamGuard-AI combines classification, intent detection, and explainability to help developers and analysts flag suspicious messages and understand why a message was classified as a scam.

---

## Table of contents

- [Project overview](#project-overview)
- [Key features](#key-features)
- [Tech stack](#tech-stack)
- [Quick demo (local)](#quick-demo-local)
- [Setup / Installation](#setup--installation)
- [Usage examples](#usage-examples)
- [Demo screenshots / GIFs](#demo-screenshots--gifs)
- [Folder structure](#folder-structure)
- [Contributing](#contributing)
- [License](#license)
- [Contact](#contact)

---

## Project overview

ScamGuard-AI aims to automatically identify scam messages (phishing, social-engineering, fraud attempts) and provide contextual information so users and operators can quickly decide on remediation. The system is designed to be:

- Accurate: uses modern NLP models for classification and intent detection.
- Explainable: returns reasons, important tokens, or local explanations (e.g., SHAP/LIME summaries).
- Easy to run: packaged with a simple web demo (Streamlit) and a small CLI for batch processing.

Use cases:
- Moderation pipelines
- Customer support triage
- Integrations with messaging platforms for automated flags

---

## Key features

- Scam classification (scam vs. not scam)
- Intent detection (e.g., "payment request", "account verification", "malware link")
- Confidence scores for each prediction
- Explainability: highlights important tokens or returns feature attributions
- Batch processing (CSV / JSONL) and single message endpoints
- Streamlit demo UI for interactive testing
- Configurable model backends (local transformer, cloud API such as Gemini / OpenAI)

---

## Tech stack

- Language: Python 3.9+
- Web demo: Streamlit
- NLP: Hugging Face Transformers / sentence-transformers (or scikit-learn models)
- Explainability: SHAP or LIME (optional)
- Optional cloud LLM: Google Gemini API or OpenAI (configured via environment variable)
- Packaging: requirements.txt or Poetry

Replace or update the above depending on the models and libraries you used in your implementation.

---

## Quick demo (local)

1. Clone the repo:
   ```
   git clone https://github.com/neerajmishra1986/ScamGuard-AI.git
   cd ScamGuard-AI
   ```

2. Create and activate a Python virtual environment:
   - macOS / Linux:
     ```
     python3 -m venv venv
     source venv/bin/activate
     ```
   - Windows (PowerShell):
     ```
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Set required environment variables (example):
   - If you use a cloud LLM (Gemini / OpenAI), create a `.env` file or export variables:
     ```
     # .env (example)
     GEMINI_API_KEY=your_gemini_api_key_here
     OPENAI_API_KEY=your_openai_api_key_here
     ```

   - macOS / Linux:
     ```
     export GEMINI_API_KEY="your_gemini_api_key_here"
     export OPENAI_API_KEY="your_openai_api_key_here"
     ```

   - Windows (PowerShell):
     ```
     $env:GEMINI_API_KEY="your_gemini_api_key_here"
     $env:OPENAI_API_KEY="your_openai_api_key_here"
     ```

5. Run the Streamlit demo:
   ```
   streamlit run app.py
   ```
   If your demo file is named differently (e.g., `Home.py` or `streamlit_app.py`), replace `app.py` with the correct filename.

6. Visit `http://localhost:8501` in your browser.

---

## Setup / Installation (detailed)

1. Prerequisites
   - Python 3.9+
   - Git
   - (Optional) CUDA-enabled GPU if running large transformer models locally

2. Install (repeat of quick steps)
   - Clone, create venv, install requirements:
     ```
     git clone https://github.com/neerajmishra1986/ScamGuard-AI.git
     cd ScamGuard-AI
     python3 -m venv venv
     source venv/bin/activate
     pip install -r requirements.txt
     ```

3. Configuration
   - Copy `.env.example` to `.env` and fill in keys, or export environment variables directly.
   - If you rely on a local model, ensure the model weights are downloaded or point to a Hugging Face model ID in your config.

4. Running tests (if present):
   ```
   pytest
   ```

---

## Usage examples

- Single inference (Python):
  ```python
  from scamguard import ScamGuard

  sg = ScamGuard(api_key="...")  # or load local model
  text = "Your account will be suspended. Click this link to verify."
  result = sg.predict(text)
  print(result)  # {label: "scam", score: 0.98, reasons: [... ]}
  ```

- CLI (if implemented):
  ```
  python cli.py --input sample_messages.csv --output predictions.csv
  ```

- Batch (CSV / JSONL):
  - Provide a CSV with a `text` column and run the batch script to get predictions appended.

---

## Demo screenshots / GIFs

Add screenshots or short GIFs to the `docs/screenshots/` or `docs/gifs/` folder and reference them here:

- docs/screenshots/home_page.png
- docs/screenshots/prediction_example.png
- docs/gifs/demo_run.gif

Example in Markdown:
![Home screen](docs/screenshots/home_page.png)
![Prediction example](docs/screenshots/prediction_example.png)

(If you don't have screenshots yet, run the Streamlit demo and capture a few — place them under `docs/screenshots/`.)

---

## Folder structure (recommended)

A clean, logical layout helps contributors and users quickly find code and assets:

- /app or /src - application source code (API, model wrappers)
- /streamlit_app or /web - Streamlit demo files
- /models - local model artifacts (or pointers/config)
- /docs - screenshots, GIFs, architecture diagrams
- /tests - unit and integration tests
- requirements.txt or pyproject.toml
- README.md
- .env.example
- .github/ - workflows (CI), issue templates

Example:
```
ScamGuard-AI/
├─ src/
│  ├─ scamguard/
│  │  ├─ __init__.py
│  │  ├─ model.py
│  │  └─ explain.py
├─ streamlit_app/
│  └─ app.py
├─ docs/
│  └─ screenshots/
├─ tests/
├─ requirements.txt
├─ README.md
```

---

## Contributing

Contributions are welcome.

- Fork the repo
- Create a feature branch: `git checkout -b feature/my-feature`
- Add tests and documentation
- Submit a pull request describing the change

Please follow the code style used in the repository and add tests for new functionality.

---

## License

This project is provided under the MIT License. See LICENSE file for details.

---

## Contact

Maintainer: neerajmishra1986

If you'd like, I can:
- Update this README directly in your repository (commit a polished version).
- Add example screenshots and a demo GIF if you provide them or point me to the demo entry file to run locally.
- Create a `.env.example` and `docs/` structure if you'd like a PR.

Would you like me to commit this README.md to the repository for you now?