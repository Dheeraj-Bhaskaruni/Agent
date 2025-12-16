"""Gradio interface for the text summarization agent."""

from __future__ import annotations

import gradio as gr

from main import TextSummarizationAgent


_agent = TextSummarizationAgent()


def summarize(text: str, sentences: int) -> str:
    """Return a summary for the provided text."""
    return _agent.summarize(text, sentence_count=sentences)


def build_demo() -> gr.Interface:
    description = (
        "Provide any block of text and choose how many sentences to keep. "
        "The agent scores sentences by word importance and returns the most relevant ones."
    )
    return gr.Interface(
        fn=summarize,
        inputs=[
            gr.Textbox(
                label="Input text",
                placeholder="Paste text to summarize",
                lines=10,
            ),
            gr.Slider(
                minimum=1,
                maximum=10,
                step=1,
                value=3,
                label="Sentences in summary",
            ),
        ],
        outputs=gr.Textbox(label="Summary", lines=6),
        title="Text Summarization Agent",
        description=description,
        examples=[
            [
                "This repository provides a simple command-line agent capable of generating "
                "extractive summaries from input text. The Hugging Face Space wraps the agent "
                "with a small web UI so you can test it in the browser."
            ],
        ],
    )


def main() -> None:
    demo = build_demo()
    demo.launch()


if __name__ == "__main__":
    main()
