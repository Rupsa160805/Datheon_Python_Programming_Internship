# Datheon_Python_Programming_Internship
# Python Mini Projects 🐍

A collection of beginner-friendly Python projects developed to strengthen programming fundamentals, logical thinking, and problem-solving skills.

This repository contains two interactive Python projects:

1. **Hangman Game** – A word-guessing game where players try to identify a hidden word by guessing letters before running out of attempts.
2. **Rule-Based Chatbot** – A simple chatbot that responds to user queries using predefined FAQs, keyword matching, and basic text processing.

---

## 📌 Projects

### 1. Hangman Game 🎮

A command-line word-guessing game built using Python.

**Features:**
- Random word selection from `EnglishWordsList.txt` file.
- Letter-by-letter guessing mechanism.
- Tracks previously guessed letters.
- Displays the hangman drawing for incorrect guesses.
- Shows winning and losing messages.
- Allows users to play interactively.

**Concepts Used:**
- Random module
- File handling
- Lists and sets
- Loops and conditional statements
- String manipulation
- User input handling

### 2. Rule-Based Chatbot 🤖

A simple command-line chatbot that provides predefined responses based on user queries.

**Features:**
- Uses an external JSON file(simple_faq.json) to store FAQs.
- Keyword-based query matching.
- Text normalization for better matching.
- Regex for text processing.
- Randomized responses where applicable.
- Handles greetings and unknown queries.
- Supports exit commands such as `bye`, `exit`, and `quit`.
- Easily expandable by adding new FAQs to the JSON file.

**Concepts Used:**
- JSON file handling
- Dictionaries and lists
- Regular expressions (`re`)
- Random module
- String manipulation
- Functions and conditional statements
- Basic rule-based NLP concepts

---

## 🛠️ Technologies Used

- **Programming Language:** Python 3
- **Libraries:** `random`, `json`, `re`
- **Development Environment:** VS Code 
- **Version Control:** Git and GitHub

---

## 📂 Repository Structure

```text
Datheon_Python_Programming_Internship/
│
├── Hangman/
│   ├── hangman.py
│   └── words.txt
│
├── Chatbot/
│   ├── chatbot.py
│   └── sample_faq.json
│
└── README.md
```

---

## 🚀 How to Run

### Prerequisites
- Python 3 installed on your system.
- A code editor or terminal.

### Clone the Repository

```bash
git clone <your-repository-url>
cd Python-Mini-Projects
```

### Run Hangman Game

```bash
cd Hangman
python hangman.py
```

### Run Chatbot

```bash
cd Chatbot
python chatbot.py
```

Make sure the supporting `words.txt` and `sample_faq.json` files are present in their respective folders.

---

## 🎯 Learning Outcomes

Through these projects, I explored:

- Writing structured Python programs.
- Working with external text and JSON files.
- Understanding data structures such as lists, sets, and dictionaries.
- Implementing randomization and pattern matching.
- Developing interactive command-line applications.
- Improving logical thinking and debugging skills.
- Organizing projects into modular and maintainable structures.

---

Developed as part of my journey in learning Python programming and building practical projects.

**Thank you for visiting this repository!** ⭐
