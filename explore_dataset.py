from datasets import load_dataset

dataset = load_dataset("sedthh/ubuntu_dialogue_qa", verification_mode="no_checks")
train_data = dataset['train']

adapted_queries = [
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

print("=== Original Ubuntu Queries vs Adapted E-commerce Queries ===\n")
for i in range(20):
    print(f"Query {i+1}")
    print(f"  ORIGINAL : {train_data[i]['INSTRUCTION']}")
    print(f"  ADAPTED  : {adapted_queries[i]}")
    print()

print("Total adapted queries:", len(adapted_queries))