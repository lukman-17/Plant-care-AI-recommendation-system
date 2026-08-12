from services.rag_service import retrieve_plant_context

context = retrieve_plant_context("Anthurium crystallinum")

print(context)