import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

class MedicalRAG:
    def __init__(self, file):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.docs = self.load_data(file)
        self.index = self.create_index()

    def load_data(self, file):
        with open(file, 'r') as f:
            return [line.strip() for line in f if line.strip()]

    def create_index(self):
        embeddings = self.model.encode(self.docs)
        embeddings = np.array(embeddings).astype('float32')

        index = faiss.IndexFlatL2(embeddings.shape[1])
        index.add(embeddings)
        return index

    def retrieve(self, query, k=5):
        q = self.model.encode([query])
        q = np.array(q).astype('float32')

        _, idx = self.index.search(q, k)
        return [self.docs[i] for i in idx[0]]