# query.py

import os
from langchain_community.llms import Ollama
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from langchain.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv

load_dotenv()

CHROMA_DIR = "chroma_store"
MODEL = os.getenv("LLM_MODEL", "mistral")

# Upgraded embedding model
embeddings = HuggingFaceEmbeddings(model_name="BAAI/bge-small-en-v1.5")
db = Chroma(persist_directory=CHROMA_DIR, embedding_function=embeddings)

retriever = db.as_retriever()

# Optional: Smarter prompt template
prompt_template = PromptTemplate.from_template(
    """
    [Context]
    {context}

    [Instruction]
    Based on the above code snippets, answer the following question clearly and precisely:

    [Question]
    {question}
    """
)

llm = Ollama(model=MODEL)

qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=retriever,
    chain_type="stuff",
    return_source_documents=True,
    chain_type_kwargs={"prompt": prompt_template}
)

def ask_question(query):
    result = qa_chain({"query": query})
    return result["result"]

if __name__ == "__main__":
    while True:
        question = input("Ask a question about your code: ")
        answer = ask_question(question)
        print("\nAnswer:", answer)
        print("\n" + "=" * 60 + "\n")
