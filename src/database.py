import chromadb
import uuid

class SIPADatabase:
    def __init__(self):
        # Lưu trữ dữ liệu bền vững vào thư mục sipa_db
        self.client = chromadb.PersistentClient(path="sipa_db")
        self.collection = self.client.get_or_create_collection("invoice_history")

    def add_invoice(self, file_name, text, metadata):
        # Mỗi hóa đơn là một ID duy nhất
        self.collection.add(
            ids=[str(uuid.uuid4())],
            documents=[text],
            metadatas=[metadata]
        )

    def query(self, query_text):
        results = self.collection.query(query_texts=[query_text], n_results=3)
        return results['metadatas'][0] if results['metadatas'] else []