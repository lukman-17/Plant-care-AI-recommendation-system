from rag.embeddings import get_embedding_model
from rag.retriever import get_retriever

embedding = get_embedding_model()

retriever = get_retriever(embedding)

docs = retriever.invoke("Rose watering sunlight")

for doc in docs:
    print("=" * 80)
    print(doc.page_content)