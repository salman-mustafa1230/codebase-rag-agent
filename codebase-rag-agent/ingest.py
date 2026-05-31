# ingest.py

import os
import glob
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv
from git import Repo
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import time

load_dotenv()

# Load GitHub repos from .env
GITHUB_REPOS = os.getenv("GITHUB_REPOS", "").split(",")
REPO_DIR = "services"
CHROMA_DIR = "chroma_store"

# Supported file extensions
SUPPORTED_EXTENSIONS = (".js", ".java", ".ts")

# Clone or pull GitHub repos
def sync_repos():
    if not os.path.exists(REPO_DIR):
        os.makedirs(REPO_DIR)
    for url in GITHUB_REPOS:
        if not url.strip():
            continue
        repo_name = url.split("/")[-1].replace(".git", "")
        local_path = os.path.join(REPO_DIR, repo_name)
        if os.path.exists(local_path):
            print(f"Pulling updates for {repo_name}...")
            repo = Repo(local_path)
            origin = repo.remotes.origin
            origin.pull()
        else:
            print(f"Cloning {repo_name}...")
            Repo.clone_from(url, local_path)

# Index code files into Chroma
def index_code():
    print("Indexing code...")
    file_paths = []
    for ext in SUPPORTED_EXTENSIONS:
        file_paths.extend(glob.glob(f"{REPO_DIR}/**/*{ext}", recursive=True))

    docs = []
    for path in file_paths:
        loader = TextLoader(path, encoding="utf-8")
        docs_in_file = loader.load()

        # Add microservice name as metadata (assumes structure: services/<microservice>/...)
        
        try:
            microservice = path.split("/")[1]  # Get folder under services
        except IndexError:
            microservice = "unknown"

        for doc in docs_in_file:
            doc.metadata["microservice"] = microservice
        print(f"microservice name: {doc.metadata}")
        docs.extend(docs_in_file)

    print(f"Loaded {len(docs)} files")

    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    splits = text_splitter.split_documents(docs)
    print(f"Split into {len(splits)} chunks")

    embeddings = HuggingFaceEmbeddings(model_name="BAAI/bge-small-en-v1.5")
    Chroma.from_documents(splits, embeddings, persist_directory=CHROMA_DIR)
    print("✅ Indexing complete")

# Watchdog for file changes
class CodeChangeHandler(FileSystemEventHandler):
    def on_any_event(self, event):
        if event.is_directory:
            return
        if event.src_path.endswith(SUPPORTED_EXTENSIONS):
            print(f"🔁 Detected change: {event.src_path}")
            index_code()

if __name__ == "__main__":
    sync_repos()
    index_code()

    event_handler = CodeChangeHandler()
    observer = Observer()
    observer.schedule(event_handler, path=REPO_DIR, recursive=True)
    observer.start()
    print("👀 Watching for changes...")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()
