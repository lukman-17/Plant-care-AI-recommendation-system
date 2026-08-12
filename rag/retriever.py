from langchain_chroma import Chroma


def get_retriever(embedding_model):

    db = Chroma(

        persist_directory="data/vector_db",

        embedding_function=embedding_model

    )

    return db.as_retriever(
        search_kwargs={"k": 5}
    )