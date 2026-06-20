from sentence_transformers import SentenceTransformer 
model = SentenceTransformer('all-MiniLM-L6-v2') 
text = "Artificial Intelligence is transforming industries" 
embedding = model.encode(text) 
print(" vector Length:", len(embedding)) 
print() 
print("First 10 values of the embedding vector:", embedding[:10]) 
