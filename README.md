# Climate Policy RAG Chatbot

This is a Retrieval-Augmented Generation (RAG) chatbot that answers questions about climate change policy using a small, curated dataset of documents (e.g., IPCC reports, policy papers, etc.).

The chatbot retrieves relevant context using semantic search and then generates a response using OpenAI's GPT-4.

---

## Project Structure

```
climate-rag/
├── extracted_texts/           # Folder containing .txt documents used for retrieval
├── src/
│   ├── rag_chatbot.py         # Main chatbot logic (retrieves and responds)
│   ├── retrieve.py            # Document indexing & semantic search using FAISS
│   └── extract_text.py        # (Optional) Tool to convert PDF to text
├── requirements.txt
├── README.md
```

---

## Setup Instructions (Windows / Mac / Linux)

### 1. Clone or unzip the project

```bash
cd climate-rag
```

### 2. Create and activate virtual environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Set OpenAI API key

You can export it manually each time:

```bash
# Windows PowerShell
$env:OPENAI_API_KEY = "your-api-key"

# macOS/Linux
export OPENAI_API_KEY="your-api-key"
```

Or create a `.env` file (if using `python-dotenv`):
```
OPENAI_API_KEY=your-api-key
```

---

### 5. Run the chatbot

```bash
python src/rag_chatbot.py
```

You will see:

```
Welcome to the Climate Policy Chatbot!
Ask a question or type 'exit' to quit.
```

---

##  Example Questions

- What does the IPCC say about renewable energy?
- What are the main mitigation strategies in global climate policy?
- How does climate change impact developing nations?
- What is the significance of limiting warming to 1.5°C?

---

## How It Works

1. **Embedding & Indexing**: `retrieve.py` uses `sentence-transformers` to embed your documents and build a FAISS index.
2. **Retrieval**: When a question is asked, the top-k similar documents are retrieved.
3. **Generation**: The context is fed into OpenAI GPT-4 via `openai.ChatCompletion` to produce a precise, policy-aware answer.

---

## Dependencies

- `openai`
- `sentence-transformers`
- `faiss-cpu`
- `tiktoken`
- `python-dotenv` (optional)

---

## License

This is a sample educational application for demonstration/testing only. Not intended for commercial use.

---

## Maintainer

Developed for the Statt ML Engineer Exercise. Questions? Contact: [yashitha.vilasagarapu@gmail.com]
