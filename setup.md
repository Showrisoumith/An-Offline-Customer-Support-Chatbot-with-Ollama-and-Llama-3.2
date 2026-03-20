# Setup Guide

## Prerequisites

Before running this project, make sure you have the following 
installed on your machine:

- Python 3.8 or higher
- Ollama (https://ollama.com)
- pip (Python package manager)

---

## Step 1 — Install Ollama

Visit https://ollama.com and download the installer for your 
operating system. Follow the installation instructions.

Verify the installation:

ollama --version
```

---

## Step 2 — Download the Llama 3.2 Model

Run this command to download the model (~2GB):

ollama pull llama3.2:3b
```

This only needs to be done once.

---

## Step 3 — Clone or Download the Project

git clone 
cd customer-support-bot
```

---

## Step 4 — Create a Virtual Environment
```bash
python3 -m venv venv
```

Activate it:
```bash
# Mac/Linux:
source venv/bin/activate

# Windows:
venv\Scripts\activate
```

---

## Step 5 — Install Python Dependencies
```bash
pip install requests datasets
```

---

## Step 6 — Make Sure Ollama is Running

On Mac — check for the Ollama icon in your menu bar.

Or start it manually:
```bash
ollama serve
```

---

## Step 7 — Run the Chatbot
```bash
python3 chatbot.py
```

The script will:
- Load both prompt templates from the prompts/ folder
- Send 20 queries to Ollama twice each (zero-shot and one-shot)
- Save all 40 responses to eval/results.md

This takes approximately 3-5 minutes to complete.

---

## Project Structure
```
customer-support-bot/
├── prompts/
│   ├── zero_shot_template.txt
│   └── one_shot_template.txt
├── eval/
│   └── results.md
├── chatbot.py
├── explore_dataset.py
├── setup.md
├── report.md
└── README.md
```

---

## Troubleshooting

**Connection error when running chatbot.py**
Make sure Ollama is running. Check for the icon in your menu 
bar or run `ollama serve` in a separate terminal.

**Model not found error**
Make sure you pulled the model first:
```bash
ollama pull llama3.2:3b
```

**Slow responses**
This is normal when running on CPU. Each response takes a few 
seconds. The full script takes 3-5 minutes to complete.

**Dataset loading error**
The Ubuntu Dialogue Corpus dataset name may have changed on 
HuggingFace. The 20 adapted queries are already hardcoded in 
chatbot.py so the dataset is only needed for exploration.