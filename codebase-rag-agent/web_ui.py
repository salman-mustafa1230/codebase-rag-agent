# web_ui.py

import os
import streamlit as st
from dotenv import load_dotenv
from langchain.chains import RetrievalQA
from langchain_community.llms import Ollama
from langchain.vectorstores import Chroma
from langchain.memory import ConversationBufferMemory
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain_huggingface import HuggingFaceEmbeddings
import re

load_dotenv()

CHROMA_DIR = "chroma_store"

# Setup embeddings and vector DB
embeddings = HuggingFaceEmbeddings(model_name="BAAI/bge-small-en-v1.5")
vectordb = Chroma(persist_directory=CHROMA_DIR, embedding_function=embeddings)
retriever = vectordb.as_retriever()

# Load Ollama model
llm = Ollama(model="mistral")

# Setup memory for reasoning
memory = ConversationBufferMemory(memory_key="chat_history")

# Streamlit UI
st.title("🧠 Agentic Code Scanner")
query = st.text_input("Ask a question about your code:", placeholder="e.g., What does the joke-ai microservice do?")
mode = st.radio("Mode", ["Similarity Search", "Full Microservice Summary"], horizontal=True)

if query:
    with st.spinner("Thinking..."):
        grouped = {}

        if mode == "Similarity Search":
            docs = retriever.get_relevant_documents(query, k=60)
            for doc in docs:
                micro = doc.metadata.get("microservice", "unknown")
                grouped.setdefault(micro, []).append(doc.page_content)
        else:
            all_docs = vectordb.get(include=['documents', 'metadatas'])
            for content, meta in zip(all_docs['documents'], all_docs['metadatas']):
                micro = meta.get("microservice", "unknown")
                grouped.setdefault(micro, []).append(content)

        # Apply basic function/class-aware chunk grouping
        def format_code_chunks(chunks):
            new_chunks = []
            for chunk in chunks:
                lines = chunk.splitlines()
                code_parts = []
                current_part = []
                for line in lines:
                    if re.match(r"\s*(function|class|def)\s+", line):
                        if current_part:
                            code_parts.append("\n".join(current_part))
                        current_part = [line]
                    else:
                        current_part.append(line)
                if current_part:
                    code_parts.append("\n".join(current_part))
                new_chunks.extend(code_parts[:3])
            return new_chunks

        formatted_input = ""
        for micro, chunks in grouped.items():
            smart_chunks = format_code_chunks(chunks)
            joined_chunks = "\n".join(smart_chunks)
            formatted_input += f"\n### Microservice: {micro}\n{joined_chunks}\n"

        # Prompt with memory to encourage chain-of-thought reasoning
        prompt = PromptTemplate(
            input_variables=["question", "context", "chat_history"],
            template="""
You are an intelligent code assistant.
{chat_history}
Given the following code snippets grouped by microservice:

{context}

Answer the user's question: {question}
Give a clear and thoughtful response grouped by microservice. Limit each answer to 3 lines per microservice.
"""
        )

        chain = LLMChain(
            llm=llm,
            prompt=prompt,
            memory=memory,
            verbose=False
        )

        # Stream response
        stream_placeholder = st.empty()
        buffer = ""

        for chunk in llm.stream(prompt.format(
            question=query,
            context=formatted_input,
            chat_history=memory.load_memory_variables({})['chat_history']
        )):
            buffer += chunk
            stream_placeholder.markdown(buffer)

        with st.expander("Show full response"):
            st.code(buffer)
