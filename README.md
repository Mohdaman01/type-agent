# type-agent

Welcome to `type-agent` — a playful Python project that turns Gemini API prompts into interactive function-calling adventures.

This repo is a tiny, runnable agent that can:
- send prompts to Gemini using `google-genai`
- handle function calls from the LLM
- read files, list directories, write files, and execute Python scripts inside a sandboxed working directory
- iterate until it gets a final response or hits a safety limit

## 🧠 What makes this cool

`type-agent` is not just a CLI wrapper for Gemini. It is designed as a small tool-driven agent:
- `main.py` sends user prompts to the model
- `call_function.py` wires Gemini function calls to local helpers
- `prompts.py` defines the system behavior that encourages safe and useful execution
- `calculator/` is the demo workspace where the agent can inspect files and run code

## 🚀 Quick start

1. Create a Python virtual environment and activate it.
2. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

3. Set your Gemini API key in a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

4. Run the agent with a prompt:

```bash
python main.py "Please inspect the calculator workspace and tell me what files are available."
```

5. Add `--verbose` for detailed function-call output:

```bash
python main.py "Run the calculator tests." --verbose
```

## 🧩 Project structure

- `main.py` — entry point and loop manager
- `call_function.py` — bridge between Gemini function calls and local Python helpers
- `prompts.py` — system prompt instructions for the agent
- `config.py` — working directory and iteration limits
- `functions/` — tool implementations for file inspection, reading, writing, and executing Python
- `calculator/` — example workspace used by the agent

## 🎯 How it works

The agent repeatedly sends the latest message history to Gemini, then checks:
- does the model request a tool call?
- if yes, execute the tool locally and feed the result back
- if no, print the final text response to the console

This allows Gemini to make intelligent decisions about reading files, writing changes, or running commands.

## 🔧 Add your own tools

The current toolkit includes:
- `get_files_info`
- `get_file_content`
- `write_file`
- `run_python_file`

You can expand this by updating `call_function.py` and adding new tool schemas in `functions/`.

## 💡 Notes

- The agent uses `WORKING_DIR` from `config.py`, so tool calls are scoped to `calculator/`
- `MAX_ITERATIONS` prevents runaway loops
- The project is intentionally simple and playful — perfect for building a prototype agent

## 📦 Requirements

- Python 3.13+
- `google-genai`
- `python-dotenv`

## 🎉 Enjoy

Build on this fun foundation to create a smarter, more capable agent. Happy coding!
