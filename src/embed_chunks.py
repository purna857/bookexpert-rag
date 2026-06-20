from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

chunks = [
    "Artificial Intelligence is transforming industries",
    "Machine Learning is a subset of AI",
    "Cricket is a popular sport"
]

embeddings = model.encode(chunks)

print("Number of embeddings:", len(embeddings))
print()

print("Dimensions of first embedding:", len(embeddings[0]))
print()

print("First 10 values of first embedding:")
print(embeddings[0][:10])