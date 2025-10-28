import requests
from bs4 import BeautifulSoup
import hashlib
from langchain.docstore.document import Document
import json
from langchain.vectorstores import OpenSearchVectorSearch
from langchain.embeddings import HuggingFaceEmbeddings
import os


class VectorStoreOpenSearchDB:
    def __init__(self, json_path: str):
        self.json_path = json_path
        
    def load_json(self):
        with open(self.json_path, 'r') as f:
            news_data = json.load(f)
        return news_data
    
    def create_documents(self, news_data):
        docs = []
        docs_ids = []
        for i in range(len(news_data)):
            article = news_data[i]
            response = requests.get(article['link'])
            if response.status_code == 200:
                article_soup = BeautifulSoup(response.content, 'html.parser')
                paragraphs = article_soup.find_all('p')
                page_content = '\n'.join([p.get_text() for p in paragraphs])
                metadata = {
                    'source': article['link'],
                    'title': article['title']
                }
                document = Document(page_content=page_content, metadata=metadata)
                doc_id = hashlib.sha256(document.metadata['title'].encode()).hexdigest()
                docs.append(document)
                docs_ids.append(doc_id)
        return docs, docs_ids

    def create_vector_store(self):
        vector_store = OpenSearchVectorSearch(
            opensearch_url="https://localhost:9200",
            http_auth=("admin", "SamplePassword1!"),
            use_ssl=False,
            verify_certs=False,
            ssl_assert_hostname=False,
            ssl_show_warn=False,
            index_name= "news_daily_index",
            embedding_function = HuggingFaceEmbeddings()
            )
        return vector_store
    
if __name__ == "__main__":
    news_json_path = './news-rag-webapp/scraped_news.json'
    try:
        vector_store_db = VectorStoreOpenSearchDB(news_json_path)
        news_data = vector_store_db.load_json()
        docs, docs_ids = vector_store_db.create_documents(news_data)
        opensearch_vector_store = vector_store_db.create_vector_store()
        opensearch_vector_store.add_documents(docs, ids=docs_ids)
    except Exception as e:
        raise e
    os.remove(news_json_path)
    print("Documents added to OpenSearch vector store.")
    