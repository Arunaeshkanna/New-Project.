# Project Explanation:-
# Advanced RAG System using Gemini 2.5 Flash

This project is a production-ready Retrieval-Augmented Generation (RAG) application that allows users to upload documents or URLs and ask natural language questions grounded strictly in the provided data. It uses semantic embeddings stored in a persistent Chroma vector database for accurate retrieval, and Gemini 2.5 Flash generates concise, hallucination-free answers using only retrieved context. The system includes confidence scoring, source attribution, and a conversational Streamlit interface, making it suitable for enterprise document intelligence and knowledge-base search.




# Tech Stack Used:-

Streamlit – Builds the interactive chat UI, file upload system, and session-based chat memory

Gemini 2.5 Flash – Generates fast, deterministic answers and rewrites long queries

LangChain – Orchestrates document loading, chunking, embeddings, retrieval, and LLM calls

PyPDFLoader / Docx2txtLoader / TextLoader / python-pptx – Extracts text from PDFs, DOCX, TXT, and PPTX files

WebBaseLoader – Scrapes and loads text content from URLs

RecursiveCharacterTextSplitter – Splits documents into overlapping semantic chunks

Sentence-Transformers (MiniLM-L6-v2) – Converts text chunks into dense vector embeddings

HuggingFaceEmbeddings – Provides the embedding interface for vectorization

ChromaDB – Stores and retrieves document embeddings using semantic similarity search

dotenv – Manages environment variables securely

Torch – Backend engine for embedding model execution

BeautifulSoup & Requests – Handles web content parsing and HTTP requests



# WORK FLOW DIAGRAM:-

User
 │
 │  Upload Documents / Enter URLs
 ▼
Document Loader
(PDF | DOCX | TXT | PPTX | Web)
 │
 ▼
Text Chunking
(RecursiveCharacterTextSplitter)
 │
 ▼
Embeddings Generation
(MiniLM – Sentence Transformers)
 │
 ▼
Vector Database
(ChromaDB – Persistent Storage)
 │
 ──────────────── Query Time ────────────────
 │
User Question
 │
 ▼
Query Rewrite (Optional)
(Gemini 2.5 Flash)
 │
 ▼
Similarity Search
(Top-K Relevant Chunks)
 │
 ▼
Context Validation
(No data → Safe fallback)
 │
 ▼
Answer Generation
(Gemini 2.5 Flash – Strict RAG)
 │
 ▼
Confidence Scoring + Source Attribution
 │
 ▼
Streamlit Chat UI Response



# MY FLOW DIAGRAM:-
<img width="371" height="759" alt="image" src="https://github.com/user-attachments/assets/b9ec6380-b7b4-4c50-a332-44c0a09da89a" />
