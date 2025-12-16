# Text Summarization Agent

This repository provides a simple agent capable of generating extractive summaries from input text. It can be run from the command line or deployed to **Hugging Face Spaces** via a lightweight Gradio interface.

## Requirements

The project targets **Python 3.10+** and uses a single dependency for the web UI:

```
gradio>=4.0.0,<5.0.0
```

## Installation

1. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows use: .venv\\Scripts\\activate
   ```
2. Upgrade `pip` inside the environment (optional but recommended):
   ```bash
   pip install --upgrade pip
   ```
3. Install the UI dependency:
   ```bash
   pip install -r requirements.txt
   ```
4. You're ready to run the agent.

## Usage

You can summarize text by passing it directly on the command line:

```bash
python main.py -n 2 "This is a simple example. It shows how the agent summarizes text. The agent picks key sentences."
```

Alternatively, pipe text via stdin:

```bash
echo "This is a simple example. It shows how the agent summarizes text. The agent picks key sentences." | python main.py -n 2
```

The `-n/--sentences` option controls how many sentences appear in the summary (default: 3).

## Run locally with the UI

Launch the Gradio demo locally to try the summarizer in your browser:

```bash
python app.py
```

Visit the printed `http://127.0.0.1:<port>` link to load the Space-like UI.

## Deploy to Hugging Face Spaces

Follow these steps to get the summarizer running in a Hugging Face Space:

1. **Create a new Space**
   - Choose **Gradio** as the Space SDK and Python as the runtime (3.10+).
2. **Clone the Space locally** (replace `<your-username>` and `<space-name>`):
   ```bash
   git clone https://huggingface.co/spaces/<your-username>/<space-name>
   cd <space-name>
   ```
3. **Copy the project files** into the Space directory: `main.py`, `app.py`, `requirements.txt`, and `README.md`.
4. **Push the files to the Space**:
   ```bash
   git add .
   git commit -m "Add summarization app"
   git push
   ```
5. **Verify the runtime**
   - Spaces will automatically install `requirements.txt` and run `app.py`.
   - If you want to pin the Python version, set it under **Settings → Hardware and runtime → Python version**.
6. **Wait for the build to finish**
   - Once the Space status turns **Running**, open the app from the Space page and try a summary.

If you prefer not to use Git, you can also upload the same files directly in the Space UI; the deployment flow is identical.
