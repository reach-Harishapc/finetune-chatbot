# LangChain AI Chatbot Examples

A collection of AI chatbot implementations using **LangChain** with various LLM providers including Google Gemini, Mistral, HuggingFace, and VectorShift. Each example demonstrates different approaches to building intelligent chatbots with **Retrieval-Augmented Generation (RAG)** and fine-tuned models.

---

## Project Structure

```
langchain-ai-chatbot-examples/
├── finetunedGeminiWithRetrievalQA.py   # Fine-tuned Gemini + RAG pipeline
├── simplefinetuneQA.py                 # Simple fine-tuned Gemini QA
├── mistralmodel.py                     # Mistral 7B + RAG pipeline
├── huggingfacemodels.py                # HuggingFace Inference API (Gemma 7B)
├── vectorshift.py                      # VectorShift pipeline integration
├── source.txt                          # Sample knowledge base document
├── finetune/                           # Directory for fine-tuning resources
├── requirements.txt                    # Python dependencies
└── README.md
```

---

## Examples Overview

### 1. Fine-Tuned Gemini with RetrievalQA (`finetunedGeminiWithRetrievalQA.py`)

The most complete example — combines a **fine-tuned Google Gemini model** with a **FAISS vector store** for retrieval-augmented generation.

**Key Features:**
- OAuth2 authentication with Google API credentials
- Custom `GenAIRunnable` wrapper for LangChain integration
- FAISS vector store with cached embeddings (`GoogleGenerativeAIEmbeddings`)
- System prompt engineering for IT & machine maintenance domain
- Interactive query-response loop

### 2. Simple Fine-Tuned QA (`simplefinetuneQA.py`)

A simpler version that directly uses the **Google Generative AI SDK** to query a fine-tuned model without the RAG pipeline.

**Key Features:**
- OAuth2 credential loading and model listing
- Direct content generation with fine-tuned model
- Configurable generation and safety settings

### 3. Mistral Model with RAG (`mistralmodel.py`)

Uses **Mistral 7B** via HuggingFace Endpoints combined with a RAG pipeline.

**Key Features:**
- HuggingFace Endpoint integration for Mistral 7B Instruct v0.2
- MistralAI embeddings with caching
- FAISS vector store for document retrieval
- Interactive query-response loop

### 4. HuggingFace Models (`huggingfacemodels.py`)

A lightweight example using the **HuggingFace Inference API** directly.

**Key Features:**
- Direct REST API calls to HuggingFace models (Google Gemma 7B IT)
- Simple request/response handling
- Error and warning management

### 5. VectorShift Pipeline (`vectorshift.py`)

Integration with the **VectorShift** platform for running pre-built AI pipelines.

**Key Features:**
- VectorShift API integration
- Pipeline execution via REST API

---

## Getting Started

### Prerequisites

- **Python 3.9+**
- API keys for the services you plan to use (Google AI, HuggingFace, VectorShift)

### Installation

1. **Clone the repository:**

   ```bash
   git clone https://github.com/reach-Harishapc/finetune-chatbot.git
   cd finetune-chatbot
   ```

2. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables:**

   Create a `resources/.env` file in the parent directory with your API keys:

   ```env
   HUGGINGFACEHUB_API_TOKEN=your_huggingface_token
   GOOGLE_API_KEY=your_google_api_key
   ```

4. **Set up Google OAuth2 (for Gemini examples):**

   Place your `client_secret.json` in the `resources/` directory (parent of the project). The first run will open a browser for OAuth2 consent, and a `token.json` will be cached for subsequent runs.

---

## Usage

### Running the Gemini RAG Chatbot

```bash
python finetunedGeminiWithRetrievalQA.py
```

You'll see an interactive prompt:

```
Query: What is machine maintenance?
Response: Machine maintenance refers to the regular procedures performed to ensure...
```

Type `exit` to quit.

### Running the Mistral RAG Chatbot

```bash
python mistralmodel.py
```

### Running the HuggingFace Example

```bash
python huggingfacemodels.py
```

### Running the Simple Fine-Tuned QA

```bash
python simplefinetuneQA.py
```

---

## Tech Stack

| Technology | Purpose |
|---|---|
| [LangChain](https://langchain.com/) | LLM orchestration framework |
| [Google Gemini](https://ai.google.dev/) | Fine-tuned generative AI model |
| [Mistral AI](https://mistral.ai/) | Open-source LLM (Mistral 7B) |
| [HuggingFace](https://huggingface.co/) | Model hosting & inference API |
| [FAISS](https://github.com/facebookresearch/faiss) | Vector similarity search |
| [VectorShift](https://vectorshift.ai/) | No-code AI pipeline platform |
| [Python-dotenv](https://pypi.org/project/python-dotenv/) | Environment variable management |

---

## Knowledge Base

The `source.txt` file serves as the knowledge base for the RAG-powered chatbots. It contains Q&A pairs about IT and machine maintenance topics. You can replace or extend this file with your own domain-specific content.

---

## Configuration

### Generation Settings

The Gemini examples use the following default generation config:

```python
generation_config = {
    "temperature": 0.9,
    "top_p": 1,
    "top_k": 1,
    "max_output_tokens": 8192,
}
```

### Safety Settings

Content safety filters are configured to block medium and above for:
- Harassment
- Hate Speech
- Sexually Explicit Content
- Dangerous Content

---

## License

This project is open source and available under the [MIT License](LICENSE).
