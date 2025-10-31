# Text Summarization Agent

This repository provides a simple command-line agent capable of generating extractive summaries from input text.

## Requirements

The project targets **Python 3.10+** and depends only on the standard library. No third-party packages are required.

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
3. You're ready to run the agent—no additional packages need to be installed.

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
