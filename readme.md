# 📄 PDF Document Search Assistant (RAG-based)

An AI-powered **Document Search Assistant** that allows users to ask questions from multiple PDF documents and receive **context-aware answers** using **semantic search** and a **local LLM**.

This project is built using **React.js (Frontend)** and **Python (FastAPI Backend)** with **ChromaDB**, **Ollama**, embeddings, and chunking (RAG architecture).

---

## 🚀 Features

- 🔍 Semantic search across multiple PDFs
- 📄 Supports multiple documents (loan policies, terms, FAQs, etc.)
- 🧠 Context-aware answers using local LLM (Ollama)
- 💾 In-memory or persistent vector database (configurable)
- 📘 Auto-generated Swagger API documentation
- 🌐 React-based simple UI
- 🔐 No external paid APIs (runs fully locally)

---

## 🏗️ System Architecture

React Frontend → FastAPI Backend → ChromaDB → Ollama → Answer

---

## 📁 Project Structure

pdf-search-assistant/
├── backend/
│ ├── app/
│ │ ├── main.py
│ │ ├── ingest.py
│ │ ├── rag.py
│ │ ├── db.py
│ │ └── utils.py
│ ├── data/pdfs/
│ ├── requirements.txt
│ └── venv/
├── frontend/
└── README.md

---

## ⚙️ Tech Stack

Backend: Python, FastAPI, ChromaDB, Ollama  
Frontend: React.js (Vite)

---

## 🧪 Setup (Quick)

1. Install Python, Node.js, Ollama
2. Backend:
   - python -m venv venv
   - pip install -r requirements.txt
   - ollama pull nomic-embed-text
   - ollama pull llama3
   - python -m app.ingest
   - uvicorn app.main:app --reload
3. Frontend:
   - npm install
   - npm run dev

---

## 📘 Swagger Docs

http://localhost:8000/docs  
http://localhost:8000/redoc

---

## 🧠 Interview Summary

This project implements a Retrieval-Augmented Generation (RAG) system using vector embeddings and a local LLM to provide accurate, document-based answers from PDF files.

---

## 📜 License

Educational / Demo use only.
