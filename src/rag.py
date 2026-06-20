import os 
from dotenv import load_dotenv 

import chromadb 
import google.generativeai as genai

from sentence_transformers import SentenceTransformer

#Load the API key from the .env file 
load_dotenv()  

genai.configure(api_key=os.getenv("GOOGLE_API_KEY")) 

#Embedding model 
embed_model = SentenceTransformer("all-MiniLM-L6-v2") 

#Gemini Modal 
llm = genai.GenerativeModel("gemini-2.5-flash")  

#Connect to ChromaDB 
client = chromadb.PersistentClient(path="vector_db")  

collection = client.get_collection(name="bookexpert")    

#User Question 
def get_answer(question):
    question_embedding = embed_model.encode(question).tolist() 
    
    #Search for relevant chunks in the ChromaDB collection based on the question embedding 
    results = collection.query(
        query_embeddings=[question_embedding],  
        n_results=3
    ) 
    
    retrieved_chunks = results["documents"][0]  
    
    #Combine the retrieved chunks into a single context string 
    context = "\n".join(retrieved_chunks)  
    
    prompt = f"""
    Context:
    {context}
    
    Question:
    {question}
 """
    response = llm.generate_content(prompt) 


    return response.text,retrieved_chunks
