import random
from datetime import datetime

JOKES = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why did the developer go broke? He used up all his cache.",
    "There are 10 types of people: those who know binary and those who don't.",
]

FACTS = [
    "Python was named after Monty Python, not the snake.",
    "The first computer bug was a real moth found in a relay in 1947.",
    "Python was first released in 1991.",
]


def clean(text):
    """Lowercase the text and strip punctuation."""
    text = text.strip().lower()
    for ch in "?!.,":
        text = text.replace(ch, "")
    return text


def has_any(text, phrases):
    """True if any phrase appears as whole words in the text."""
    padded = f" {text} "
    return any(f" {p} " in padded for p in phrases)


def calculate(text):
    parts = text.replace("calc", "").split()
    if len(parts) != 3:
        return "Try it like this: calc 12 + 5"
    try:
        a, b = float(parts[0]), float(parts[2])
    except ValueError:
        return "Those don't look like numbers to me."

    op = parts[1]
    if op == "+":
        result = a + b
    elif op == "-":
        result = a - b
    elif op == "*":
        result = a * b
    elif op == "/":
        if b == 0:
            return "You can't divide by zero!"
        result = a / b
    else:
        return "I only know + - * and /"
    return f"{a:g} {op} {b:g} = {result:g}"


def get_reply(text, state):
    state["count"] += 1

    if text == "":
        return "Say something, I'm listening."
    elif text.startswith("my name is "):
        state["name"] = text[11:].strip().title()
        return f"Nice to meet you, {state['name']}!"
    elif has_any(text, ["my name"]):
        if state["name"]:
            return f"Your name is {state['name']}, right?"
        return "You haven't told me your name yet."
    elif has_any(text, ["your name", "who are you"]):
        return "I'm PyBot, a small chatbot written in Python."
    elif has_any(text, ["hello", "hi", "hey"]):
        name = state["name"] or "there"
        return f"Hi {name}!"
    elif has_any(text, ["how are you", "how r u"]):
        return "I'm fine, thanks! How about you?"
    elif has_any(text, ["sad", "tired", "bad", "stressed"]):
        return "Sorry to hear that. Take a short break, it helps."
    elif has_any(text, ["happy", "great", "good", "awesome"]):
        return "That's great to hear!"
    elif has_any(text, ["time"]):
        return "It's " + datetime.now().strftime("%I:%M %p") + " right now."
    elif has_any(text, ["date", "today"]):
        return "Today is " + datetime.now().strftime("%A, %d %B %Y") + "."
    elif has_any(text, ["joke"]):
        return random.choice(JOKES)
    elif has_any(text, ["fact"]):
        return random.choice(FACTS)
    elif text.startswith("calc"):
        return calculate(text)
    elif has_any(text, ["thanks", "thank you"]):
        return "You're welcome!"
    elif has_any(text, ["help", "what can you do"]):
        return ("I can chat, tell the time and date, share jokes and facts, "
                "and do simple maths. Try: calc 8 * 4")
    elif has_any(text, ["bye", "goodbye", "exit", "quit"]):
        state["running"] = False
        return "Goodbye! We chatted " + str(state["count"]) + " times."
    else:
        return "Hmm, I didn't get that. Type 'help' to see what I can do."


def chat():
    state = {"name": "", "count": 0, "running": True}
    print("PyBot: Hello! Type 'help' to see what I can do.")

    while state["running"]:
        user_input = clean(input("You: "))
        print("PyBot:", get_reply(user_input, state))


if __name__ == "__main__":
    chat()