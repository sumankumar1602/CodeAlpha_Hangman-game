# Basic Chatbot

A simple rule-based chatbot that responds to predefined user inputs.

## Goal
Build a chatbot that recognizes a handful of common phrases (greetings,
small talk, thanks, goodbye) and replies with fitting, predefined responses.

## Features
- Recognizes greetings ("hello", "hi", "hey"), small talk ("how are you",
  "what is your name"), gratitude ("thanks"), and more
- Falls back gracefully to a "I don't understand" message for unrecognized
  input, with a `help` command to see supported phrases
- Ignores trailing punctuation and capitalization differences
  (e.g., "Hello!" and "hello" both work)
- Ends the conversation cleanly on "bye", "exit", "quit", or "goodbye"

## Key Concepts Used
`if-elif`, functions, loops, input/output

## How to Run
```bash
python3 basic_chatbot.py
```

## How to Use
1. Run the script — the chatbot greets you first.
2. Type messages like `hello`, `how are you`, or `thanks`.
3. Type `help` at any time to see what the bot understands.
4. Type `bye` (or `exit`/`quit`/`goodbye`) to end the conversation.

## Customization
Add new keyword/response pairs by editing the `RESPONSES` dictionary at the
top of `basic_chatbot.py`, and adjust matching rules inside `get_response()`.
