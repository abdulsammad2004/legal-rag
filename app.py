
import os
import gradio as gr
from pypdf import PdfReader
from pinecone import Pinecone, ServerlessSpec
from groq import Groq
import hashlib

# ── Clients ───────────────────────────────────────────────────────────────────
def get_groq_client():
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY not set")
    return Groq(api_key=api_key)

def get_pinecone_client():
    api_key = os.environ.get("PINECONE_API_KEY")
    if not api_key:
        raise ValueError("PINECONE_API_KEY not set")
    return Pinecone(api_key=api_key)

INDEX_NAME = "legal-rag"
EMBED_MODEL = "multilingual-e5-large"
GROQ_MODEL = "llama-3.3-70b-versatile"
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

# ── Text Processing ───────────────────────────────────────────────────────────
def extract_text_from_pdf(file_path: str) -> str:
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

def chunk_text(text: str, chunk_size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP):
    words = text.split()
    chunks = []
    i = 0
    while i < len(words):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)
        i += chunk_size - overlap
    return chunks

# ── Pinecone Operations ───────────────────────────────────────────────────────
def ensure_index(pc: Pinecone):
    existing = [idx.name for idx in pc.list_indexes()]
    if INDEX_NAME not in existing:
        pc.create_index(
            name=INDEX_NAME,
            dimension=1024,
            metric="cosine",
            spec=ServerlessSpec(cloud="aws", region="us-east-1")
        )

def embed_and_upsert(pc: Pinecone, chunks: list, doc_id: str):
    index = pc.Index(INDEX_NAME)
    embeddings = pc.inference.embed(
        model=EMBED_MODEL,
        inputs=chunks,
        parameters={"input_type": "passage", "truncate": "END"}
    )
    vectors = []
    for i, (chunk, emb) in enumerate(zip(chunks, embeddings)):
        vectors.append({
            "id": f"{doc_id}-chunk-{i}",
            "values": emb["values"],
            "metadata": {"text": chunk, "doc_id": doc_id, "chunk_index": i}
        })
    for i in range(0, len(vectors), 100):
        index.upsert(vectors=vectors[i:i+100])
    return len(vectors)

def retrieve_context(pc: Pinecone, query: str, doc_id: str, top_k: int = 5) -> list:
    index = pc.Index(INDEX_NAME)
    query_embedding = pc.inference.embed(
        model=EMBED_MODEL,
        inputs=[query],
        parameters={"input_type": "query", "truncate": "END"}
    )
    results = index.query(
        vector=query_embedding[0]["values"],
        top_k=top_k,
        include_metadata=True,
        filter={"doc_id": {"$eq": doc_id}}
    )
    return [match["metadata"]["text"] for match in results["matches"]]

# ── Groq Answer Generation ────────────────────────────────────────────────────
def generate_answer(query: str, context_chunks: list) -> str:
    context = "\n\n---\n\n".join(context_chunks)
    client = get_groq_client()
    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a legal document assistant. Answer questions based strictly "
                    "on the provided document context. Be precise, cite relevant clauses "
                    "when possible, and use plain language to explain legal terms. "
                    "If the answer is not in the context, clearly state that."
                )
            },
            {
                "role": "user",
                "content": f"Context from the legal document:\n{context}\n\nQuestion: {query}"
            }
        ],
        max_tokens=1000,
        temperature=0.2
    )
    return response.choices[0].message.content

# ── State ─────────────────────────────────────────────────────────────────────
current_doc_id = {"value": None}

# ── Gradio Handlers ───────────────────────────────────────────────────────────
def process_document(file, pinecone_api_key, groq_api_key):
    if not file:
        return "Please upload a PDF file.", gr.update(interactive=False)
    if not pinecone_api_key.strip():
        return "Please enter your Pinecone API key.", gr.update(interactive=False)
    if not groq_api_key.strip():
        return "Please enter your Groq API key.", gr.update(interactive=False)

    os.environ["PINECONE_API_KEY"] = pinecone_api_key.strip()
    os.environ["GROQ_API_KEY"] = groq_api_key.strip()

    try:
        text = extract_text_from_pdf(file.name)
        if not text.strip():
            return "Could not extract text from PDF.", gr.update(interactive=False)

        chunks = chunk_text(text)
        doc_id = hashlib.md5(os.path.basename(file.name).encode()).hexdigest()[:12]
        current_doc_id["value"] = doc_id

        pc = get_pinecone_client()
        ensure_index(pc)
        num_chunks = embed_and_upsert(pc, chunks, doc_id)

        return (
            f"Document processed successfully.\n"
            f"Chunks indexed: {num_chunks}\n"
            f"Model: {GROQ_MODEL}\n\n"
            f"You can now ask questions about the document.",
            gr.update(interactive=True)
        )
    except Exception as e:
        return f"Error: {str(e)}", gr.update(interactive=False)


def answer_question(question, pinecone_api_key, groq_api_key, history):
    if not question.strip():
        return history, ""
    if not current_doc_id["value"]:
        history.append({"role": "user", "content": question})
        history.append({"role": "assistant", "content": "Please upload and process a document first."})
        return history, ""

    os.environ["PINECONE_API_KEY"] = pinecone_api_key.strip()
    os.environ["GROQ_API_KEY"] = groq_api_key.strip()

    try:
        pc = get_pinecone_client()
        context_chunks = retrieve_context(pc, question, current_doc_id["value"])
        if not context_chunks:
            answer = "No relevant content found in the document for this question."
        else:
            answer = generate_answer(question, context_chunks)
    except Exception as e:
        answer = f"Error: {str(e)}"

    history.append({"role": "user", "content": question})
    history.append({"role": "assistant", "content": answer})
    return history, ""


# ── Gradio UI ─────────────────────────────────────────────────────────────────
with gr.Blocks(title="Legal Document Q&A") as demo:

    gr.HTML("""
        <div class="header">
            <h1 style="font-size:2rem;font-weight:700;color:#1e293b;">Legal Document Q&A</h1>
            <p style="color:#64748b;">Upload a contract or legal document and ask questions about it</p>
            <p style="color:#94a3b8;font-size:0.85rem;">Powered by Pinecone + Groq (llama-3.3-70b)</p>
        </div>
    """)

    with gr.Row():
        with gr.Column(scale=1):
            gr.Markdown("### Configuration")
            pinecone_key = gr.Textbox(
                label="Pinecone API Key",
                placeholder="pcsk_...",
                type="password"
            )
            groq_key = gr.Textbox(
                label="Groq API Key",
                placeholder="gsk_...",
                type="password"
            )
            gr.Markdown("### Upload Document")
            pdf_upload = gr.File(label="Upload Legal PDF", file_types=[".pdf"])
            process_btn = gr.Button("Process Document", variant="primary")
            status_output = gr.Textbox(label="Status", lines=4, interactive=False)

        with gr.Column(scale=2):
            gr.Markdown("### Ask Questions")
            chatbot = gr.Chatbot(label="Conversation", height=450)
            with gr.Row():
                question_input = gr.Textbox(
                    placeholder="e.g. What are the termination clauses?",
                    label="Your Question",
                    scale=4,
                    interactive=False
                )
                ask_btn = gr.Button("Ask", variant="primary", scale=1)

            gr.Examples(
                examples=[
                    ["What are the main obligations of each party?"],
                    ["What are the termination conditions?"],
                    ["Are there any penalty clauses?"],
                    ["What is the contract duration?"],
                    ["What jurisdiction governs this contract?"],
                ],
                inputs=question_input,
                label="Example Questions"
            )

    process_btn.click(
        fn=process_document,
        inputs=[pdf_upload, pinecone_key, groq_key],
        outputs=[status_output, question_input]
    )
    ask_btn.click(
        fn=answer_question,
        inputs=[question_input, pinecone_key, groq_key, chatbot],
        outputs=[chatbot, question_input]
    )
    question_input.submit(
        fn=answer_question,
        inputs=[question_input, pinecone_key, groq_key, chatbot],
        outputs=[chatbot, question_input]
    )

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    demo.launch(server_name="0.0.0.0", server_port=port, share=False)