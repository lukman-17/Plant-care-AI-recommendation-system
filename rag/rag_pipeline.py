import os

from rag.loader import load_documents
from rag.chunker import split_documents
from rag.embeddings import get_embedding_model
from rag.vector_store import create_vector_store


def build_vector_database():

    folder = "data/research_papers"

    docs = load_documents(folder)

    print(f"Loaded {len(docs)} pages")

    chunks = split_documents(docs)

    print(f"Created {len(chunks)} chunks")

    embeddings = get_embedding_model()

    create_vector_store(chunks, embeddings)

    print("Vector Database Created Successfully")