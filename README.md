# Tweet Generator & Reflection Agent (LangGraph + Ollama)

A local AI reflection agent built with **LangGraph**, **LangChain**, and **Ollama** (`qwen2.5:7b`). The workflow iteratively drafts a tech tweet, critiques it from the perspective of a viral X/Twitter influencer, and revises the post across multiple feedback loops.

## Architecture

The application uses a cyclic `StateGraph` (`MessagesState`) with two nodes:

1. **`generate` (`generation_node`)**: Drafts an initial tweet from the user's prompt or revises the previous draft based on critique.
2. **`reflect` (`reflection_node`)**: Evaluates the latest draft and provides actionable feedback on length, hook strength, virality, and style, returning the critique as a `HumanMessage` so the generator treats it as user revision feedback.
3. **`should_continue`**: Checks the message history length after each generation pass. Once the conversation exceeds 6 messages (3 generation-reflection cycles), the graph terminates at `END`.

```mermaid
flowchart TD
    START([START]) --> generate
    generate --> should_continue{"len(messages) > 6?"}
    should_continue -- Yes --> END([END])
    should_continue -- No --> reflect
    reflect --> generate
```

## Project Structure

```text
.
├── chains.py      # Prompt templates and Ollama LCEL chains (generate_chain, reflect_chain)
├── main.py        # LangGraph StateGraph definition, routing logic, and execution entrypoint
├── .env           # Optional environment variables (e.g., LangSmith tracing)
└── README.md
```

## Prerequisites

* **Python 3.10+**
* **Ollama** installed and running locally ([ollama.com](https://ollama.com))
* The `qwen2.5:7b` model pulled locally:
  ```bash
  ollama pull qwen2.5:7b
  ```

## Installation

1. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install langgraph langchain-core langchain-ollama python-dotenv
   ```

3. *(Optional)* Create a `.env` file if you want to enable LangSmith tracing:
   ```env
   LANGCHAIN_TRACING_V2=true
   LANGCHAIN_API_KEY=your_langsmith_api_key
   LANGCHAIN_PROJECT=tweet-reflection-agent
   ```

## Usage

Run the graph entrypoint:

```bash
python main.py
```

### Example Execution Flow

1. **Input**: `"Write a short tweet about AI agents."`
2. **`generate`**: Produces initial tweet draft (`AIMessage`).
3. **`reflect`**: Critiques hook, clarity, and engagement potential (`HumanMessage`).
4. **`generate`**: Rewrites the tweet incorporating the critique (`AIMessage`).
5. Repeats until `len(state["messages"]) > 6`, then prints the full progression of drafts and critiques.

## Customization

* **Change the LLM**: Update `ChatOllama(model="qwen2.5:7b")` in `chains.py` to any local Ollama model (e.g., `llama3.2:latest`).
* **Adjust Iteration Count**: Modify the message threshold `if len(messages) > 6:` in `should_continue` (`main.py`) to run fewer or more reflection cycles.
