from rag.embeddings import get_embedding_model
from rag.retriever import get_retriever

# Load only once when the app starts
embedding_model = get_embedding_model()
retriever = get_retriever(embedding_model)


def retrieve_plant_context(plant_name: str) -> str:
    """
    Retrieve relevant research paper content for a given plant.
    """

    query = f"""
    {plant_name}

    watering requirements
    sunlight requirements
    humidity
    soil
    irrigation
    temperature
    plant care
    """

    docs = retriever.invoke(query)

    context = "\n\n".join([doc.page_content for doc in docs])

    return context