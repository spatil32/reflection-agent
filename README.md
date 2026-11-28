# Tweet Generator & Reflection Agent (LangGraph + Ollama)

A local AI reflection agent built with **LangGraph**, **LangChain**, and **Ollama** (`qwen2.5:7b`). The workflow iteratively drafts a tech tweet, critiques it from the perspective of a viral X/Twitter influencer, and revises the post across multiple feedback loops.

## Architecture

The application uses a cyclic `StateGraph` (`MessagesState`) with two nodes:

1. **`generate` (`generation_node`)**: Drafts an initial tweet from the user's prompt or revises the previous draft based on critique.
2. **`reflect` (`reflection_node`)**: Evaluates the latest draft and provides actionable feedback on length, hook strength, virality, and style, returning the critique as a `HumanMessage` so the generator treats it as user revision feedback.
3. **`should_continue`**: Checks the message history length after each generation pass. Once the conversation exceeds 6 messages (3 generation-reflection cycles), the graph terminates at `END`.

```mermaid
"
flowchart TD
    START([START]) --> generate
    generate --> should_continue{"len(messages) > 6?"}
    should_continue -- Yes --> END([END])
    should_continue -- No --> reflect
    reflect --> generate
"
