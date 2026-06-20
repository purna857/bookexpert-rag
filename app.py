import os
import streamlit as st 
from src.rag import get_answer 
st.title("📚 BookExpert RAG Chat") 

uploaded_file= st.file_uploader("Upload a PDF file", type=["pdf"])
if uploaded_file:
    pdf_path = os.path.join("data", uploaded_file.name) 
    with open(pdf_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    st.success(f"Uploaded file: {uploaded_file.name}")




#Stores Chat History 
if "messages" not in st.session_state:
    st.session_state.messages = [] 
#Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

#chat input
question = st.text_input("Ask a question about the document:")  

#when user asks a question, store it in the session state and display it in the chat message container  
if question:
    st.session_state.messages.append({"role":"user","content":question}) 
    with st.chat_message("user"):
        st.write(question)
    
    #Generate answer using RAG model and display it in the chat message container 
    with st.spinner("Generating answer..."):    
        answer,chunks = get_answer(question) 
    
    #Show Assistant's response in the chat message container
    with st.chat_message("assistant"):
        st.write(answer) 
        with st.expander("📄 View Retrieved Chunks"):
            for i, chunk in enumerate(chunks, start=1):
                st.write(f"Chunk {i}")
                st.write(chunk)
                st.divider()
    st.session_state.messages.append({"role":"assistant","content":answer})