# LangChain GenAI

My code from learning Generative AI with LangChain, following the **https://www.youtube.com/playlist?list=PLKnIA16_RmvaTbihpo4MtzVm4XOQa0ER0** playlist by CampusX.

---

## 01 · LangChain Models

How to use LLMs, chat models and embedding models in LangChain, through APIs and locally.

**What I learned**
- **OpenAI (API):** chat models and embeddings *(code written, not run — no API key)*
- **Gemini (API):** chat models and embeddings using a Google API key
- **Hugging Face (API):** running hosted models through the Hugging Face Inference API
- **Hugging Face (Local):** downloading and running models on my own machine
- **Embeddings:** turning text into vectors
- **Document similarity:** finding the most relevant document for a query using cosine similarity (scikit-learn)

**Folder:** [`langchain_models/`](./langchain_models)

---

## Progress

- [x] Models
- [ ] Prompts
- [ ] Structured Output
- [ ] Output Parsers
- [ ] Chains
- [ ] Runnables
- [ ] Document Loaders
- [ ] Text Splitters
- [ ] Vector Stores
- [ ] Retrievers
- [ ] RAG
- [ ] Tools & Agents

---

## Setup

```bash
git clone https://github.com/maria-rahmani/langchain-genai.git
cd langchain-genai
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file in the root folder:

```
GOOGLE_API_KEY=your-gemini-key
HUGGINGFACEHUB_API_TOKEN=your-hf-token
```

---

## Tech Stack

Python · LangChain · Google Gemini · Hugging Face · scikit-learn