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
print(document[0]["page"])  # Print the page number of the first document
    # Print the first 1000 characters of the extracted text