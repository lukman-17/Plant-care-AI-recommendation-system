# Plant Care AI Recommendation System 🌿🤖

An intelligent plant health assessment and personalized care recommendation system powered by Google's Gemini models and Retrieval-Augmented Generation (RAG).

## 📌 Project Overview

**Plant Care AI** is designed to analyze plant images, identify potential diseases or care issues, and provide customized, actionable recommendations to keep your plants healthy. By combining multi-modal AI vision capabilities with a local vector database for knowledge retrieval, the system delivers precise diagnostic insights and tailored plant care routines.

---

## 🚀 Key Features

* **Visual Plant Diagnostics**: Identifies plant species, health issues, pest infestations, and nutrient deficiencies from uploaded images.
* **Retrieval-Augmented Generation (RAG)**: Leverages ChromaDB vector storage to query specific botanical knowledge and care guidelines.
* **Smart Care Recommendations**: Generates step-by-step instructions for watering, sunlight, soil management, and treatment plans.
* **Fast & Efficient AI**: Powered by **Gemini 2.5 Flash** for rapid vision analysis and context-aware responses.

---

## 🛠️ Tech Stack

* **Language**: Python 3.12
* **LLM & Vision**: Google Gemini (Gemini 2.5 Flash)
* **Vector Database**: ChromaDB
* **RAG Framework**: Custom Python Retrieval Pipeline
* **Environment Management**: Python `venv` & `python-dotenv`

---

## 📂 Repository Structure

```text
plant-care-ai/
├── config/              # Application settings & configuration
├── data/                # Vector store database & raw botanical datasets
├── models/              # Gemini client & vision model wrappers
├── rag/                 # Retriever components for RAG
├── services/            # Core business logic (care recommendations)
├── app.py               # Main application entry point
├── build_db.py          # Script to build and populate ChromaDB
├── requirements.txt     # Python dependencies
└── .gitignore           # Ignored files (venv, secrets, cache)


## ⚙️ Installation & Setup
1. Clone the Repository

git clone [https://github.com/lukman-17/Plant-care-AI-recommendation-system.git](https://github.com/lukman-17/Plant-care-AI-recommendation-system.git)
cd plant-care-ai

2. Set Up Virtual Environment
python -m venv venv
# On Windows (PowerShell):
venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

3. Install Dependencies
pip install -r requirements.txt

4. Configure Environment Variables
Create a .env file in the root directory and add your Google Gemini API key:
GEMINI_API_KEY=your_gemini_api_key_here


🚀 Usage
1. Build Vector Database: Populate ChromaDB with plant care data before running the app.
python build_db.py

2. Run the Application:
python app.py


