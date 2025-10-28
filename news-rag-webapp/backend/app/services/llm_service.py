from flask import request, jsonify
from app.core.rag_pipeline import RAGPipeline

class LLMService:
    def __init__(self):
        self.rag_pipeline = RAGPipeline()

    def generate_answer(self, user_query):
        try:
            # Use the RAG pipeline to generate an answer based on the user query
            answer = self.rag_pipeline.get_answer(user_query)
            return jsonify({"answer": answer}), 200
        except Exception as e:
            return jsonify({"error": str(e)}), 500

llm_service = LLMService()