from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from vectordb import get_vector_db

load_dotenv()

# 🔒 Single LLM instance (NO streaming)
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0,
    timeout=20  # ⏱️ HARD STOP (VERY IMPORTANT)
)

def maybe_rewrite_query(query):
    # Rewrite ONLY if query is long or vague
    if len(query.split()) <= 5:
        return query

    prompt = f"""
Rewrite the following question into a short,
clear search query for document retrieval.

Question:
{query}

Return ONLY the rewritten query.
"""
    try:
        return llm.invoke(prompt).content.strip()
    except:
        return query  # fallback

def answer_question(query):
    db = get_vector_db()

    # 🧠 Optional query rewrite (FAST)
    search_query = maybe_rewrite_query(query)

    # 🔍 Vector search (FAST)
    docs = db.similarity_search(search_query, k=3)

    # ❌ Truly no data
    if not docs:
        return (
            "The requested information is not available in the provided documents.",
            [],
            0.0
        )

    # ⚡ Smaller context = faster
    context = "\n\n".join(d.page_content[:500] for d in docs)

    if len(context.strip()) < 150:
        return (
            "The requested information is not available in the provided documents.",
            [],
            0.0
        )

    # 📊 Confidence score
    confidence = round(min(1.0, len(docs) / 3), 2)

    prompt = f"""
You are a strict RAG assistant.

Rules:
- Answer ONLY using the context.
- Be precise and concise.
- Do NOT guess.
- If answer is missing, say:
  "The requested information is not available in the provided documents."

Context:
{context}

Question:
{query}
"""

    try:
        answer = llm.invoke(prompt).content.strip()
    except Exception:
        answer = "The system is temporarily unable to answer. Please try again."

    sources = []
    for d in docs:
        src = d.metadata.get("source", "Unknown")
        page = d.metadata.get("page", "N/A")
        sources.append(f"{src} – page {page}")

    return answer, list(set(sources)), confidence
