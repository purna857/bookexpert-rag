import chromadb
from sentence_transformers import SentenceTransformer
model = SentenceTransformer("all-MiniLM-L6-v2") 
client = chromadb.PersistentClient(path="vector_db")
collection = client.get_or_create_collection(name="bookexpert") 
Question = "What is AI?" 
question_embedding = model.encode(Question).tolist() 
results = collection.query(
    query_embeddings=[question_embedding],
    n_results=2
)
print(results["documents"]) 
