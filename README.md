# B.A.S.E — Bounded Answer System Engine
### FAQ AI Chatbot | Phase 1 Capstone Project

---

## What is B.A.S.E?

B.A.S.E (Bounded Answer System Engine) is a terminal-based FAQ chatbot built entirely in Python.
It is called "Bounded" because it works within the limits of a fixed dataset — it knows what it knows,
and it's honest about what it doesn't. The system can understand natural language questions, clean
and categorize user input, match the best answer from a 1,000+ question dataset, and remember
your conversation history across sessions.

This project was built as the Phase 1 capstone of the AI Mastery Roadmap —
a 7-phase journey from Zero Python to Fully Automated AI Engineer.

---

## Main Motive

The goal of this project was to demonstrate all core Python fundamentals learned in Phase 1:

- Working with variables, data types, and control flow
- Writing functions and using OOP concepts
- Reading and writing JSON files
- Handling user input and errors gracefully
- Building a real, working application from scratch — not just following a tutorial

Beyond the basic spec, this project also explores user authentication, session management,
conversation history, and a custom NLP matching pipeline — all built using only Python standard library.

---

## Tools and Technologies Used

| Tool / Library     | Purpose                                      |
|--------------------|----------------------------------------------|
| Python 3.11+       | Core programming language                    |
| json               | Reading and writing data files               |
| hashlib            | SHA-256 password hashing for security        |
| re                 | Regular expressions for input cleaning       |
| os                 | File existence checks                        |
| datetime           | Live date and time responses                 |
| random             | Random greeting and response selection       |
| time               | Typewriter animation effect                  |

No third-party libraries. No pip installs. Pure Python.

---

## What It Does

- User Registration and Login with SHA-256 hashed passwords
- New user or returning user detection on startup
- Per-user conversation history saved to JSON, organized by date
- Load and view old conversations from previous sessions
- 1,034 pre-built question-answer pairs covering AI, ML, programming, and tech topics
- Natural language input handling — understands casual phrasing, not just exact questions
- Live date and time responses when asked
- Friendly typewriter-style output for a better terminal experience
- Graceful handling of empty inputs, invalid choices, and unknown questions

---

## How It Works — The Approach

### 1. Input Cleaning
When the user types a question, the system first cleans it:
- Converts to lowercase
- Removes special characters using regex
- Strips extra whitespace

### 2. Intent Categorization
The cleaned input is checked against three word lists:
- Greeting words (hi, hello, hey, etc.)
- Question words (what, how, why, explain, etc.)
- Random talk words (joke, fact, story, etc.)

Based on matches, the input is categorized as Greeting, Question, RandomTalk, or a combination.

### 3. Filler Word Removal
Over 150 common filler words and phrases are removed from the input
(e.g. "can you tell me about", "hey explain", "i want to know about")
to extract the core topic the user is asking about.

### 4. Answer Matching — Two Stage
**Stage 1 — Exact Match:**
The system checks if the cleaned question exists as an exact key in the dataset.
If found, that answer is returned immediately.

**Stage 2 — Fuzzy Match (Jaccard Similarity):**
If no exact match, the system:
1. Finds all dataset keys that contain any word from the extracted topic
2. Scores each matched key against the full question using Jaccard similarity
   (ratio of common words to total unique words)
3. Returns the answer with the highest similarity score

### 5. Conversation History
Every user input and bot response is saved to conversationHistory.json,
organized by user ID and date. On login, returning users can choose to
view their previous conversations before starting a new one.

---

## Project Structure

```
Phase1-Project FAQ AI/
│
├── FAQ-AI-Main.py          — Entry point, detects new or returning user
├── UserAuthentication.py   — Registration, login, session management
├── GoToHomePage.py         — Main chat loop, conversation loader
├── helperFunctions.py      — NLP pipeline, matching logic, utility functions
├── Set_Up_JSON.py          — User data setup and storage
│
├── dataset.json            — 1,034 question-answer pairs
├── users.json              — Registered user accounts (hashed passwords)
├── conversationHistory.json — Per-user chat history by date
├── currentSessionUser.json — Active session data (cleared on logout)
└── project.json            — App metadata and first-run flag
```

---

## How to Run

1. Make sure Python 3.11 or above is installed
2. Clone or download this repository
3. Open a terminal in the project folder
4. Run the following command:

```bash
python FAQ-AI-Main.py
```

No additional installations required.

---

## Sample Interaction

```
=========================
Login
=========================

Enter User Id: ganesh
Enter Your Password: ****

Welcome Back, Ganesh :)
New Conversation (Y) / Load Old Conversation (N) : Y

==============================================================================

You : what is machine learning

Bot : Machine learning is a branch of artificial intelligence where systems
learn from data to improve their performance without being explicitly programmed...

You : how does a neural network work

Bot : A neural network is a computational model inspired by the human brain...

You : Quit

Bot : Sure, Happy To Assist You Today, Hope You Gonna Come Back Soon... :)
```

---

## About the Creator

Built by **Ganesh Reddy** as part of the AI Mastery Roadmap — Phase 1 Capstone.

> *"A system that has limitations and can work only with a limited dataset —
> but within those limits, it does its job well."*

---

*Part of a 7-phase journey from Zero Python to Fully Automated AI Assistant.*
