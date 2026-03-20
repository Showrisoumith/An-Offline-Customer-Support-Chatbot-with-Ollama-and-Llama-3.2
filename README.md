# Offline Customer Support Chatbot

A fully offline AI-powered customer support chatbot built using 
Ollama and Meta's Llama 3.2 3B model. No internet connection 
required after setup. No customer data ever leaves your machine.

---

## What This Project Does

This project simulates a real-world engineering challenge — 
building a capable AI customer support chatbot that operates 
completely offline for a fictional e-commerce store called 
Chic Boutique.

It compares two prompt engineering techniques:
- **Zero-Shot Prompting** — instructions only, no examples
- **One-Shot Prompting** — instructions plus one worked example

20 customer queries were adapted from the Ubuntu Dialogue Corpus 
and tested against both methods. All 40 responses were manually 
scored on Relevance, Coherence, and Helpfulness.

---

## Key Results

| Method | Avg Relevance | Avg Coherence | Avg Helpfulness | Overall |
|---|---|---|---|---|
| Zero-Shot | 3.70 | 4.40 | 3.70 | 3.93 |
| One-Shot | 3.80 | 4.60 | 3.80 | 4.07 |

One-shot prompting outperformed zero-shot prompting overall, 
with the clearest advantage on queries requiring specific 
step-by-step guidance.

---

## Why Local LLMs Matter

Cloud-based AI services like OpenAI and Google require sending 
customer data to external servers. This creates privacy risks 
under regulations like GDPR, CCPA, and India's DPDP Act 2023.

Running an LLM locally means:
- Zero data leaves your machine
- No API costs
- No internet dependency after setup
- Full compliance with data privacy regulations

---

## Tech Stack

| Tool | Purpose |
|---|---|
| Ollama | Local LLM server |
| Llama 3.2 3B | The AI model |
| Python | Script language |
| requests | API communication |
| datasets | Load Ubuntu corpus |

---

## Project Structure
```
customer-support-bot/
├── prompts/
│   ├── zero_shot_template.txt    ← Zero-shot prompt
│   └── one_shot_template.txt     ← One-shot prompt
├── eval/
│   └── results.md                ← All responses + scores
├── chatbot.py                    ← Main script
├── explore_dataset.py            ← Dataset exploration
├── setup.md                      ← How to run this project
├── report.md                     ← Full analysis report
└── README.md                     ← This file
```

---

## How to Run

See [setup.md](setup.md) for full instructions.

Quick start:
```bash
# Install dependencies
pip install requests datasets

# Pull the model
ollama pull llama3.2:3b

# Run the chatbot
python3 chatbot.py
```

---

## Limitations

- Model has no access to real store data
- Slow on CPU hardware
- Can hallucinate specific UI details
- No conversation memory between queries

---

## Future Improvements

- Add RAG to connect model to real store data
- Use a larger model like Mistral 7B
- Implement conversation memory
- Deploy on GPU for faster responses
```

---

## Save both files with `Cmd + S`

---

## Your Project is Now 100% Complete!

Let's do a final checklist:
```
customer-support-bot/
├── prompts/
│   ├── zero_shot_template.txt    ✅
│   └── one_shot_template.txt     ✅
├── eval/
│   └── results.md                ✅ (with scores)
├── chatbot.py                    ✅
├── explore_dataset.py            ✅
├── setup.md                      ✅
├── report.md                     ✅
└── README.md                     ✅