import os
import tiktoken
from openai import OpenAI
from retrieve import create_index, search

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Load tokenizer for gpt-4
tokenizer = tiktoken.encoding_for_model("gpt-4")
MAX_INPUT_TOKENS = 6000  # Leave headroom for output

def truncate_to_token_limit(texts, max_tokens=MAX_INPUT_TOKENS):
    tokens = []
    result = []
    for doc in texts:
        doc_tokens = tokenizer.encode(doc)
        if len(tokens) + len(doc_tokens) > max_tokens:
            break
        tokens += doc_tokens
        result.append(doc)
    return "\n\n".join(result)

docs_path = "extracted_texts"
index, texts = create_index(docs_path)

def ask_question(question):
    # Step 1: Retrieve and truncate
    retrieved_docs = search(question, index, texts, top_k=5)
    context = truncate_to_token_limit(retrieved_docs)

    system_prompt = (
        "You are a helpful assistant answering questions about climate change policy. "
        "Use the provided context to answer the question clearly and concisely."
    )

    try:
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}\nAnswer:"}
            ],
            temperature=0.3,
            max_tokens=500,
        )
        return response.choices[0].message.content.strip()

    except Exception as e:
        return f"Error calling OpenAI API: {e}"
if __name__ == "__main__":
    print("Welcome to the Climate Policy Chatbot!")
    print("Ask a question or type 'exit' to quit.\n")

    while True:
        user_input = input("You: ")
        if user_input.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break

        answer = ask_question(user_input)
        print(f"Bot: {answer}\n")

