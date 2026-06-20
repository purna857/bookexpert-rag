import chromadb
from sentence_transformers import SentenceTransformer

from chunk_pdf import get_chunks 

model = SentenceTransformer("all-MiniLM-L6-v2")

pdf_chunks = get_chunks()

text_chunks = [chunk['text'] for chunk in pdf_chunks] 

embeddings = model.encode(text_chunks).tolist() 

client = chromadb.PersistentClient(path="vector_db") 

collection = client.get_or_create_collection(name="bookexpert")  

collection.add(
    ids=[str(i) for i in range(len(pdf_chunks))],
    documents=text_chunks,
    embeddings=embeddings,       
) 

print("Data added to ChromaDB collection successfully!") 
print("Total number of documents in the collection:", collection.count())

# print("Number of embeddings:", len(embeddings))
# print()

# print("Dimensions of first embedding:", len(embeddings[0]))
# print()

# print("First 10 values of first embedding:")
# print(embeddings[0][:10])