# Customer Support Chatbot — Evaluation Report

## 1. Introduction

When I started this project, the central question I wanted to answer 
was simple: can a small AI model running entirely on a laptop actually 
handle real customer support questions? No cloud, no internet, no 
sending sensitive data to external servers — just a local model doing 
its best to help customers.

This matters more than it might seem at first. Every day, e-commerce 
companies handle thousands of customer messages containing names, 
addresses, order histories, and payment details. Sending all of that 
to a third-party AI service creates real privacy risks. Regulations 
like GDPR in Europe and India's DPDP Act 2023 make this a legal 
concern too, not just a technical one.

So I built a chatbot using Ollama to run Meta's Llama 3.2 3B model 
locally on my machine, tested it against 20 realistic customer 
queries, and compared two different ways of instructing the model — 
zero-shot prompting and one-shot prompting. Here is what I found.

---

## 2. How I Set Everything Up

### 2.1 Where the Questions Came From

I needed realistic customer questions to test the chatbot with. 
Rather than making them up from scratch, I used the Ubuntu Dialogue 
Corpus — a dataset of thousands of real technical support 
conversations. I went through the dataset and picked 20 conversations 
that had a natural parallel in e-commerce.

The adaptation process was straightforward once I got the hang of it. 
The core problem in each technical question usually mapped cleanly 
onto a shopping problem:

- Someone asking "my USB drive is not being recognized" became 
  "my gift card is not being recognized at checkout"
- Someone asking "how do I check server logs" became 
  "how do I find my full order details and invoice number"
- Someone asking "my screen resolution keeps resetting" became 
  "my order total keeps changing in my cart"

The idea was to keep the same underlying frustration — something 
isn't working, or I can't find something — just in a shopping 
context instead of a technical one.

### 2.2 The Two Prompt Styles I Tested

The whole point of this experiment was to compare two ways of 
talking to the AI:

**Zero-Shot** means you just give the AI its role and ask the 
question. No examples, no hand-holding. You're trusting that the 
model already knows how to respond well from its training.

**One-Shot** means you give the AI its role, show it one perfect 
example of a question and answer, and then ask the real question. 
The idea is that seeing one good example helps the model understand 
exactly what tone, length, and format you want.

Both templates told the model it was a support agent for a fictional 
store called Chic Boutique and asked it to keep responses under 3 
sentences.

### 2.3 How I Scored the Responses

After the script generated all 40 responses, I read through each 
one and scored it on three things:

- **Relevance** — did it actually answer what was asked?
- **Coherence** — was it well written and easy to understand?
- **Helpfulness** — would a real customer find this useful?

Each was scored 1 to 5. I tried to be honest rather than generous 
— a response that just said "please contact our support team" 
without any real guidance scored low on helpfulness even if it 
was politely written.

---

## 3. What I Found

### 3.1 The Numbers

| Prompting Method | Avg Relevance | Avg Coherence | Avg Helpfulness | Overall |
|---|---|---|---|---|
| Zero-Shot | 3.70 | 4.40 | 3.70 | 3.93 |
| One-Shot | 3.80 | 4.60 | 3.80 | 4.07 |

One-shot came out ahead but honestly not by a huge margin. The 
difference was real but subtle — about 0.14 points overall. What 
was more interesting was looking at where each method won and lost.

### 3.2 When One-Shot Clearly Helped

The biggest difference between the two methods showed up on 
questions that needed specific step-by-step guidance.

Take Query 5 — a customer who couldn't find the option to delete 
their account. The zero-shot response was vague — it suggested 
checking "Account Settings or My Profile" without any real 
direction. The one-shot response was noticeably better — it walked 
through the steps clearly, telling the customer to log in, click 
their username, go to Account Settings, and look for the delete 
option there.

The same pattern showed up in Query 13, where a customer wanted 
to clean up their order history. Zero-shot admitted it couldn't 
find any option and gave an unhelpful suggestion about checking 
emails. One-shot gave a clear policy-style answer — orders can't 
be deleted, but returns can be started from the order history page. 
That's actually useful information.

What I think happened is that the example in the one-shot template 
showed the model what a good answer looks like — direct, structured, 
and actionable. Without that example, the model sometimes defaulted 
to overly cautious responses that redirected customers without 
actually helping them.

### 3.3 When Both Methods Did Equally Well

For straightforward factual questions both methods performed 
identically and both did really well.

Query 4 asked whether payment information was secure at checkout. 
Both the zero-shot and one-shot responses scored 5 out of 5 across 
all three criteria. They both correctly mentioned SSL encryption, 
both were clearly written, and both would genuinely reassure a 
worried customer.

Query 10 asked about filtering products by category — again both 
methods nailed it, describing the categories tab and search bar 
clearly. These kinds of general e-commerce questions are exactly 
where a small local model performs well because the answers don't 
require store-specific knowledge.

### 3.4 When Both Methods Struggled

The most honest part of this report is this section. Both methods 
fell apart on questions that required the model to know something 
specific about the store.

Query 2 asked whether order invoices could be downloaded as a PDF. 
Both methods essentially said they didn't know. That's technically 
the honest answer — the model really doesn't know whether Chic 
Boutique has that feature. But from a customer's perspective it's 
a frustrating non-answer. Both responses scored just 2 out of 5 
on helpfulness.

Query 9 about changing notification preferences back to defaults 
went similarly. Neither method could give specific steps because 
notification settings look completely different on every platform. 
The model did its best but the responses felt generic and 
unhelpful.

This was the most important lesson of the whole experiment — the 
model's biggest weakness isn't its writing ability, it's its lack 
of access to real information about the actual store.

### 3.5 Something Interesting About Coherence

One thing that surprised me was how consistently high the coherence 
scores were. Almost every single response — good or bad — scored 
4 or above on coherence. The model writes well. It uses polite 
language, proper grammar, and a friendly tone almost every time.

The problem is never how it writes. The problem is what it knows. 
Llama 3.2 3B is a capable writer that is sometimes working with 
incomplete information — and that gap shows up in relevance and 
helpfulness much more than in coherence.

---

## 4. What I Learned and What Could Be Better

### 4.1 Is This Model Good Enough for Real Customer Support?

My honest answer is — not on its own, but it's a promising 
foundation.

For general questions about security, browsing, and account 
navigation it does genuinely well. A real customer asking these 
questions would get a helpful, friendly response. But the moment 
a customer asks something store-specific — about a specific 
policy, their actual order, or a feature that may or may not 
exist — the model struggles.



## 5. Final Thoughts

This project taught me that building a privacy-preserving AI 
chatbot is genuinely achievable with free, open-source tools. 
The entire experiment ran on my laptop with no API keys, no 
subscription fees, and no customer data leaving my machine.

One-shot prompting outperformed zero-shot prompting overall — 
average score of 4.07 versus 3.93 — and the qualitative 
difference was clearest on questions requiring structured guidance. 
But the more important finding is that prompt engineering alone 
can only take you so far. The model's knowledge ceiling is the 
real bottleneck, and solving that requires connecting it to real 
store data.

With that one addition — RAG — I genuinely believe this 
architecture could power a production-ready customer support 
system that keeps customer data completely private. That feels 
like a worthwhile thing to build.