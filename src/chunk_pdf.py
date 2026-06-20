from pypdf import PdfReader
pdf_path = "data/ArtificialIntelligenceWhatisit-RiturajMahato.pdf" 

reader = PdfReader(pdf_path)

print("Number of pages:", len(reader.pages))

document = [] 
for page_num ,page in enumerate(reader.pages,start=1):
    text = page.extract_text()
    
    if text:
        document.append({
            "page":page_num,
            "source":pdf_path,
            "text":text
                           
     })

chunk_size = 500
overlap_size = 50 
step = chunk_size - overlap_size

chunks = [] 

for doc in document:

    text = doc["text"] 

    for i in range(0,len(text),step):

        chunk = text[i:i+chunk_size] 
        chunks.append({
            "page":doc["page"],
            "source":doc["source"],
            "text":chunk
        }) 


def get_chunks():
    return chunks
# print("Total number of chunks:", len(chunks))
# print() 
# # print(chunks[0]["chunk"][:100])  # Print the text of the first chunk
# # print() 
# # print(chunks[1]["chunk"][:100])  # Print the text of the second chunk 
# # print()
# # print("Page number of the first chunk:", chunks[1]["page"])  # Print the page number of the first chunk 
# print("Chunk 1:")
# print(chunks[0]["chunk"][-100:])

# print("\n" + "="*50 + "\n")

# print("Chunk 2:")
# print(chunks[1]["chunk"][:100])