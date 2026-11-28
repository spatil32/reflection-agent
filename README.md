# LangGraph Tweet Generator & Reflection Agent

A self-improving Twitter/X post generator built with **LangGraph**, **LangChain**, and **Ollama**. The application uses a cyclic reflection pattern where a generator agent drafts a tweet and a critic agent iteratively evaluates and refines it until a turn limit is reached.

## Architecture

The workflow operates as a stateful directed graph (`StateGraph`) with two primary nodes:

1. **Generate (`generate`)**: Acts as a tech Twitter influencer assistant (`qwen2.5:7b`) that drafts or revises a tweet based on the conversation history and any received critique.
2. **Reflect (`reflect`)**: Acts as a viral Twitter influencer that evaluates the generated tweet on length, virality, and style, returning actionable feedback as a `HumanMessage` to guide the next revision.

```mermaid
graph TD
    __start__([Start]) --> generate
    generate -->|len(messages) <= 6| reflect
    generate -->|len(messages) > 6| __end__([End])
    reflect --> generate
```

## Project Structure

```text
.
├── chains.py       # Prompt templates, Ollama LLM setup, and LCEL chains
├── main.py         # LangGraph state machine definition, routing logic, and entrypoint
├── .env            # Optional environment variables (e.g., LangSmith tracing)
└── README.md       # Project documentation
```

## Prerequisites

* **Python**: 3.10 or higher
* **Ollama**: Installed and running locally ([Download Ollama](https://ollama.com/))
* **Qwen 2.5 (7B) Model**: Pulled locally via Ollama

```bash
ollama pull qwen2.5:7b
```

## Installation

1. **Clone the repository** (or navigate to your project directory):
   ```bash
   cd your-project-directory
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install langchain-core langchain-ollama langgraph python-dotenv
   ```

4. **Configure environment variables** (optional, for LangSmith observability):
   Create a `.env` file in the root directory:
   ```env
   LANGCHAIN_TRACING_V2=true
   LANGCHAIN_API_KEY=your_api_key_here
   LANGCHAIN_PROJECT=langgraph-tweet-reflection
   ```

## Usage

1. Ensure the Ollama service is running in the background (`ollama serve`).
2. Run the main script:
   ```bash
   python main.py
   ```

The script prints the Mermaid diagram representation of the compiled graph, invokes the reflection loop with an initial prompt, and outputs each generation and critique turn in sequence.

## Customization

* **Change the LLM**: Update `model="qwen2.5:7b"` in `chains.py` to any local model supported by Ollama (e.g., `llama3.2`, `mistral`, `gemma2`).
* **Adjust Reflection Iterations**: Modify the message threshold in `should_continue` inside `main.py` (`if len(messages) > 6:`) to increase or decrease the number of revision cycles.
