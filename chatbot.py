import json
import os
import random
import re


DEFAULT_INTENTS = {
    "greeting": {
        "patterns": [r"\bhi\b", r"\bhello\b", r"\bhey\b", r"\bgood\s+(morning|afternoon|evening)\b"],
        "responses": [
            "Hello! I'm your support assistant. How can I help you today?",
            "Hi there! Ask me about our business hours or product FAQs."
        ]
    },
    "business_hours": {
        "patterns": [r"\bhours\b", r"\btiming(s)?\b", r"\bopen\b", r"\bclose\b", r"\bworking\s+days\b"],
        "responses": [
            "Our business hours are Monday to Saturday, 9:00 AM to 6:00 PM. We are closed on Sundays."
        ]
    },
    "product_faq": {
        "patterns": [r"\bprice\b", r"\bpricing\b", r"\brefund\b", r"\breturn\b", r"\bwarranty\b", r"\bproduct(s)?\b"],
        "responses": [
            "Most products include a 1-year warranty and a 7-day return option. What specific product detail do you need?"
        ]
    },
    "fallback": {
        "responses": [
            "I'm not sure I understood that. Try asking about business hours, refunds, warranty, or product FAQs."
        ]
    }
}

EXIT_COMMANDS = {"bye", "exit", "quit"}


def load_intents(filepath: str = "faq.json") -> dict:
    """Load intents from a JSON file safely, falling back to DEFAULT_INTENTS."""
    if not os.path.exists(filepath):
        return DEFAULT_INTENTS

    try:
        with open(filepath, "r", encoding="utf-8") as file:
            data = json.load(file)
            if isinstance(data, dict) and data:
                return data
    except (json.JSONDecodeError, OSError) as exc:
        print(f"[Warning] Could not load '{filepath}' ({exc}). Using built-in FAQ rules.")

    return DEFAULT_INTENTS


def normalize_input(user_text: str) -> str:
    """Normalize user input by stripping whitespace and converting to lowercase."""
    return re.sub(r"\s+", " ", user_text.strip().lower())


def match_intent(normalized_text: str, intents: dict) -> tuple[str, str]:
    """Match normalized text against regex patterns and return (intent_name, response)."""
    for intent_name, intent_data in intents.items():
        if intent_name == "fallback":
            continue

        patterns = intent_data.get("patterns", [])
        responses = intent_data.get("responses", [])

        for pattern in patterns:
            try:
                if re.search(pattern, normalized_text, flags=re.IGNORECASE):
                    if responses:
                        return intent_name, random.choice(responses)
            except re.error:
                # Fallback to substring check if a pattern in JSON is plain text
                if pattern.lower() in normalized_text and responses:
                    return intent_name, random.choice(responses)

    fallback_responses = intents.get("fallback", {}).get(
        "responses",
        ["Sorry, I didn't understand that. Please try rephrasing your question."]
    )
    return "fallback", random.choice(fallback_responses)


def run_chatbot(faq_path: str = "faq.json") -> None:
    """Run the interactive terminal chatbot with simple state tracking."""
    intents = load_intents(faq_path)
    state = "GREETING"

    print("=" * 60)
    print("Rule-Based Support Assistant Started")
    print("Type 'bye', 'exit', or 'quit' to end the conversation.")
    print("=" * 60)
    print(f"Bot [{state}]: Hello! How can I assist you today?")

    while True:
        try:
            raw_input = input("\nYou: ")
        except (KeyboardInterrupt, EOFError):
            state = "EXIT"
            print(f"\nBot [{state}]: Goodbye! Have a great day.")
            break

        cleaned_input = normalize_input(raw_input)

        if not cleaned_input:
            print(f"Bot [{state}]: Please type a message or enter 'exit' to quit.")
            continue

        if cleaned_input in EXIT_COMMANDS:
            state = "EXIT"
            print(f"Bot [{state}]: Thank you for chatting with us. Goodbye!")
            break

        state = "INTENT_IDENTIFICATION"
        intent_name, reply = match_intent(cleaned_input, intents)
        state = "RESOLUTION" if intent_name != "fallback" else "GREETING"

        print(f"Bot [{state} | {intent_name}]: {reply}")


if __name__ == "__main__":
    run_chatbot("faq.json")