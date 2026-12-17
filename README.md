# Rule-Based Interactive Terminal Assistant / Chatbot

A responsive terminal-based conversational assistant built in Python using regular expressions (`re`), JSON intent configuration, input normalization, conversational state tracking, fallback handling, and clean exit commands.

## Features

- **Multi-Intent Recognition:** Matches user queries against keyword and regular expression patterns for greetings, business hours, product FAQs, and custom intents.
- **JSON Dataset Support:** Loads intent rules and responses dynamically from `faq.json`, with built-in fallback rules if the file is missing or malformed.
- **Input Normalization:** Cleans extra whitespace, normalizes text casing, and handles empty or unexpected inputs safely.
- **Conversational State Management:** Tracks conversation stages (`GREETING` → `INTENT_IDENTIFICATION` → `RESOLUTION` / `EXIT`) during the terminal session.
- **Graceful Fallback & Clean Exit:** Provides helpful fallback responses for unrecognized inputs and exits cleanly on `bye`, `exit`, or `quit` (or `Ctrl+C`).

## Project Structure

```text
rule-based-chatbot/
├── chatbot.py
├── faq.json
└── README.md