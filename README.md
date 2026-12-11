# Anime Recommender System

An end-to-end Retrieval-Augmented Generation (RAG) and LLMOps anime recommendation web application built with **LangChain**, **Groq**, **ChromaDB**, **HuggingFace Sentence Transformers**, and **Streamlit**. Users describe their preferences in natural language and receive tailored anime recommendations grounded in a vectorized anime synopsis dataset.

## Features

- **Natural-Language Recommendations:** Accepts free-form preference queries (e.g., *"light-hearted anime in a school setting"*) and returns context-aware recommendations.
- **Semantic Vector Search:** Indexes anime titles, genres, and synopses into a persistent **ChromaDB** vector store using HuggingFace sentence embeddings.
- **Fast LLM Inference:** Uses **Groq** (`groq/compound-mini`) via `langchain-groq` for low-latency recommendation generation.
- **Modular LLMOps Architecture:** Clean separation of data loading, vector store construction, prompt templating, recommendation pipeline, structured logging, and custom exception handling.
- **Deployment Ready:** Includes a production `Dockerfile` and Kubernetes deployment manifest (`llmops-k8s.yaml`).

## Project Structure

```text
.
├── app/
│   └── app.py                  # Streamlit web interface with cached pipeline initialization
├── config/
│   └── config.py               # Environment variable loading (GROQ_API_KEY, MODEL_NAME)
├── pipeline/
│   ├── build_pipeline.py       # Offline data ingestion and ChromaDB vector store builder
│   └── pipeline.py             # Runtime AnimeRecommendationPipeline orchestration
├── src/
│   ├── data_loader.py          # CSV dataset preprocessing
│   ├── vector_store.py         # ChromaDB & HuggingFace embeddings builder/loader
│   ├── prompt_template.py      # Structured RAG prompt template
│   └── recommender.py          # LangChain retrieval + Groq LLM chain
├── utils/
│   ├── logger.py               # Application logging utility
│   └── custom_exception.py     # Custom exception wrapper with traceback context
├── data/                       # Anime synopsis CSV datasets
├── chroma_db/                  # Persisted Chroma vector database
├── Dockerfile                  # Container image definition (Python 3.12-slim, port 8501)
├── llmops-k8s.yaml             # Kubernetes deployment & service manifest
├── requirements.txt
└── setup.py
```

## Getting Started

### Prerequisites

- Python 3.12+
- A [Groq](https://console.groq.com/) API key

### Local Setup

```bash
git clone https://github.com/Nims001/Anime_Recommender.git
cd Anime_Recommender

# Create virtual environment and install package + dependencies
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
```

Create a `.env` file in the project root:

```env
GROQ_API_KEY="your-groq-api-key"
```

### Build Vector Store (Optional)

A pre-built ChromaDB store is included in `chroma_db/`. To rebuild it from the raw CSV dataset:

```bash
python3 pipeline/build_pipeline.py
```

### Run the Web App

```bash
streamlit run app/app.py
```

Open `http://localhost:8501` in your browser.

### Run with Docker

```bash
docker build -t anime-recommender .
docker run -p 8501:8501 --env-file .env anime-recommender
```

## Tech Stack

- **Orchestration & LLM:** LangChain, `langchain-groq` (`groq/compound-mini`)
- **Vector Store & Embeddings:** ChromaDB, HuggingFace `sentence-transformers`
- **Frontend:** Streamlit
- **Data & Packaging:** Pandas, `python-dotenv`, Docker, Kubernetes
