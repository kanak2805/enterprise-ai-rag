import sys
from pathlib import Path
import time
import json
import streamlit as st

# ------------------------------------
# FIX PYTHON PATH (MUST BE FIRST)
# ------------------------------------
ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(ROOT))

from app.database import init_db
from app.services.rag.rag_chat import ask_rag

# ------------------------------------
# SAFE DB INIT (RUN ONLY ONCE)
# ------------------------------------
if "db_initialized" not in st.session_state:
    init_db()
    st.session_state.db_initialized = True
    print("🟡 DB INIT DONE (ONCE)")

# ------------------------------------
# PAGE CONFIG
# ------------------------------------
st.set_page_config(
    page_title="Ask My Docs",
    page_icon="🤖",
    layout="centered"
)

# ------------------------------------
# CSS
# ------------------------------------
with open("frontend/style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

# ------------------------------------
# SESSION STATE
# ------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ------------------------------------
# SIDEBAR
# ------------------------------------
with st.sidebar:

    st.title("🤖 Ask My Docs")

    st.caption("Enterprise Knowledge Assistant")

    st.divider()

    st.success("Knowledge Base Loaded")

    st.markdown("""
    **Features**

    - Hybrid Retrieval
    - BM25 + Vector Search
    - Cross Encoder Reranking
    - Source Citations
    - RAGAS Evaluation
    """)

    st.divider()

    st.download_button(
        "📥 Export Chat",
        data=json.dumps(st.session_state.messages, indent=2),
        file_name="chat_export.json",
        use_container_width=True
    )

    if st.button("🗑 New Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# ------------------------------------
# HERO SECTION
# ------------------------------------
if len(st.session_state.messages) == 0:

    st.markdown("""
        <div class="hero">
            <h1>Ask My Documents</h1>
            <p>AI-powered enterprise knowledge assistant</p>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("### Example Questions")

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("Electrode dimensions", use_container_width=True):
            st.session_state["preset"] = "What are electrode dimensions?"

    with col2:
        if st.button("Testing records", use_container_width=True):
            st.session_state["preset"] = "What testing records must be maintained?"

    with col3:
        if st.button("Storage requirements", use_container_width=True):
            st.session_state["preset"] = "What are storage requirements?"

# ------------------------------------
# CHAT HISTORY
# ------------------------------------
for msg in st.session_state.messages:

    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

        if msg.get("sources"):
            with st.expander("Sources"):
                for source in msg["sources"]:
                    st.markdown(
                        f"""
                        📄 **{source['file']}**
                        • Page {source['page']}
                        """
                    )

# ------------------------------------
# INPUT HANDLING
# ------------------------------------
question = st.session_state.pop("preset", None)

user_input = st.chat_input("Ask anything about your documents...")

if user_input:
    question = user_input

# ------------------------------------
# MAIN RAG FLOW
# ------------------------------------
if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Searching documents..."):
            answer, citations = ask_rag(question)

        placeholder = st.empty()
        text = ""

        for word in answer.split():
            text += word + " "
            placeholder.markdown(text)
            time.sleep(0.01)

        if citations:
            with st.expander("Sources"):
                for source in citations:
                    st.markdown(
                        f"""
                        📄 **{source['file']}**
                        • Page {source['page']}
                        """
                    )

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "sources": citations
    })

    st.rerun()

# import sys
# from pathlib import Path
# import time

# ROOT = Path(__file__).resolve().parent.parent
# sys.path.append(str(ROOT))

# import streamlit as st
# from app.services.rag.rag_chat import ask_rag

# # -----------------------------------
# # PAGE CONFIG
# # -----------------------------------

# st.set_page_config(
#     page_title="Enterprise AI Assistant",
#     page_icon="🤖",
#     layout="wide"
# )

# # -----------------------------------
# # CUSTOM CSS
# # -----------------------------------

# with open("frontend/style.css") as f:
#     st.markdown(
#         f"<style>{f.read()}</style>",
#         unsafe_allow_html=True
#     )

# # -----------------------------------
# # SESSION STATE
# # -----------------------------------

# if "messages" not in st.session_state:
#     st.session_state.messages = []

# # -----------------------------------
# # SIDEBAR
# # -----------------------------------

# with st.sidebar:

#     st.title("🤖 Enterprise AI")

#     st.markdown("---")

#     st.metric(
#         "Chat Messages",
#         len(st.session_state.messages)
#     )

#     st.metric(
#         "Documents",
#         "1"
#     )

#     st.metric(
#         "Retrieval",
#         "Hybrid"
#     )

#     st.markdown("---")

#     st.subheader("Knowledge Base")

#     st.markdown("""
#     📄 Product Guide

#     🔍 BM25 Retrieval

#     🧠 Vector Search

#     🎯 Cross Encoder Reranker

#     📚 Citation Enforcement

#     📈 RAGAS Evaluation
#     """)

#     st.markdown("---")

#     if st.button(
#         "🗑️ Clear Conversation",
#         use_container_width=True
#     ):
#         st.session_state.messages = []
#         st.rerun()

# # -----------------------------------
# # HEADER
# # -----------------------------------

# st.markdown(
#     """
#     <div class="hero">
#         <h1>🤖 Enterprise AI Assistant</h1>
#         <p>
#         Hybrid Retrieval • Cross Encoder Reranking • Citations • RAGAS
#         </p>
#     </div>
#     """,
#     unsafe_allow_html=True
# )

# # -----------------------------------
# # SUGGESTED QUESTIONS
# # -----------------------------------

# if len(st.session_state.messages) == 0:

#     st.markdown("### Try asking")

#     col1, col2, col3 = st.columns(3)

#     with col1:
#         st.info(
#             "What are electrode dimensions?"
#         )

#     with col2:
#         st.info(
#             "What testing records must be maintained?"
#         )

#     with col3:
#         st.info(
#             "What are storage requirements?"
#         )

# # -----------------------------------
# # CHAT HISTORY
# # -----------------------------------

# for msg in st.session_state.messages:

#     with st.chat_message(msg["role"]):

#         st.markdown(msg["content"])

#         if msg.get("sources"):

#             with st.expander(
#                 "📚 Sources Used",
#                 expanded=False
#             ):

#                 cols = st.columns(
#                     min(len(msg["sources"]), 4)
#                 )

#                 for i, source in enumerate(msg["sources"]):

#                     cols[i % len(cols)].markdown(
#                         f"""
#                         **📄 {source['file']}**

#                         Page {source['page']}
#                         """
#                     )

# # -----------------------------------
# # CHAT INPUT
# # -----------------------------------

# question = st.chat_input(
#     "Ask anything about your documents..."
# )

# if question:

#     st.session_state.messages.append(
#         {
#             "role": "user",
#             "content": question
#         }
#     )

#     with st.chat_message("user"):
#         st.markdown(question)

#     with st.chat_message("assistant"):

#         with st.spinner(
#             "Searching documents..."
#         ):

#             answer, citations = ask_rag(question)

#         placeholder = st.empty()

#         streamed_text = ""

#         for word in answer.split():

#             streamed_text += word + " "

#             placeholder.markdown(streamed_text)

#             time.sleep(0.01)

#         with st.expander(
#             "📚 Sources Used",
#             expanded=False
#         ):

#             cols = st.columns(
#                 min(len(citations), 4)
#             )

#             for i, source in enumerate(citations):

#                 cols[i % len(cols)].markdown(
#                     f"""
#                     **📄 {source['file']}**

#                     Page {source['page']}
#                     """
#                 )

#     st.session_state.messages.append(
#         {
#             "role": "assistant",
#             "content": answer,
#             "sources": citations
#         }
#     )