from flask import request, jsonify
from app.services.llm_service import generate_answer
from app.services.vector_db_service import retrieve_articles

class RAGPipeline:
    def __init__(self):
        pass

    def process_query(self, user_query):
        # Retrieve relevant articles from the vector database
        articles = retrieve_articles(user_query)

        # Generate an answer using the language model based on the retrieved articles
        answer = generate_answer(user_query, articles)

        return answer

rag_pipeline = RAGPipeline()

def handle_query():
    user_query = request.json.get('query')
    if not user_query:
        return jsonify({"error": "No query provided"}), 400

    answer = rag_pipeline.process_query(user_query)
    return jsonify({"answer": answer})