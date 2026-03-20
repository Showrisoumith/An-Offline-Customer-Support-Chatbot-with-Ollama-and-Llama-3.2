import requests
import json
import os

# ─── Constants 
OLLAMA_ENDPOINT = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"

# ─── 20 Adapted E-commerce Queries 
queries = [
    "How do I undo a recent change to my account settings?",
    "Can I download my order invoice as a PDF?",
    "The product images on your site look dark and unclear, can you fix this?",
    "Is my payment information secure when I checkout?",
    "I am trying to delete my account but I cannot find the option.",
    "How do I find my full order details and invoice number?",
    "Why is a basic feature like order tracking not available on your site?",
    "How do I check if my payment went through successfully?",
    "How do I change my default notification preferences back to what they were?",
    "Is there a way to filter and search for products by category?",
    "How do I make sure my saved address is used automatically at checkout?",
    "My gift card is not being recognized at checkout.",
    "Can I delete old orders from my order history to clean it up?",
    "Where can I find detailed information about your return policy?",
    "How do I see a simple summary of my recent orders?",
    "How do I move an item from my cart to my wishlist?",
    "Is it safe to save my credit card details on your website?",
    "Where can I find the full product catalogue for your latest collection?",
    "Where can I find a history of all changes made to my account?",
    "I am trying to upload a product review video but keep getting an unsupported format error.",
]

# ─── Load Prompt Templates 
def load_template(filepath):
    with open(filepath, "r") as f:
        return f.read()

# ─── Query Ollama API 
def query_ollama(prompt):
    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }
    try:
        response = requests.post(OLLAMA_ENDPOINT, json=payload)
        response.raise_for_status()
        return json.loads(response.text).get("response", "").strip()
    except requests.exceptions.RequestException as e:
        print(f"Error querying Ollama: {e}")
        return "Error: Could not get a response from the model."

# ─── Main Logic ───────────────────────────────────────────
def main():
    # Load both templates
    zero_shot_template = load_template("prompts/zero_shot_template.txt")
    one_shot_template  = load_template("prompts/one_shot_template.txt")

    # Make sure eval folder exists
    os.makedirs("eval", exist_ok=True)

    # Open results file
    with open("eval/results.md", "w") as results_file:

        # Write header
        results_file.write("# Chatbot Evaluation Results\n\n")
        results_file.write("## Scoring Rubric\n\n")
        results_file.write("- **Relevance (1-5):** How well does the response address the query?\n")
        results_file.write("- **Coherence (1-5):** Is the response grammatically correct and clear?\n")
        results_file.write("- **Helpfulness (1-5):** Does the response provide a useful, actionable answer?\n\n")
        results_file.write("---\n\n")

        # Write table header
        results_file.write("| Query # | Customer Query | Prompting Method | Response | Relevance (1-5) | Coherence (1-5) | Helpfulness (1-5) |\n")
        results_file.write("|---------|---------------|------------------|----------|-----------------|-----------------|-------------------|\n")

        # Loop through all queries
        for i, query in enumerate(queries):
            query_num = i + 1
            print(f"\nProcessing Query {query_num}/20: {query[:50]}...")

            # Format prompts
            zero_shot_prompt = zero_shot_template.replace("{query}", query)
            one_shot_prompt  = one_shot_template.replace("{query}", query)

            # Get responses from Ollama
            print(f"  Getting zero-shot response...")
            zero_shot_response = query_ollama(zero_shot_prompt)

            print(f"  Getting one-shot response...")
            one_shot_response  = query_ollama(one_shot_prompt)

            # Clean responses for markdown table
            zero_shot_clean = zero_shot_response.replace("\n", " ").replace("|", "-")
            one_shot_clean  = one_shot_response.replace("\n", " ").replace("|", "-")

            # Write to results file
            results_file.write(f"| {query_num} | {query} | Zero-Shot | {zero_shot_clean} | | | |\n")
            results_file.write(f"| {query_num} | {query} | One-Shot  | {one_shot_clean}  | | | |\n")

            # Also print to terminal
            print(f"  Zero-Shot: {zero_shot_response[:80]}...")
            print(f"  One-Shot:  {one_shot_response[:80]}...")

        results_file.write("\n---\n")
        results_file.write("\n*Scores to be filled in manually after reviewing responses.*\n")

    print("\n✅ Done! Results saved to eval/results.md")

# ─── Run ──────────────────────────────────────────────────
if __name__ == "__main__":
    main()