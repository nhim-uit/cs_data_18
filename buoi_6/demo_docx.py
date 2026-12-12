from docx import Document

doc = Document("./cover_letters/le_van_c.docx")
text = ""

# print(doc.paragraphs[0].text)

for paragraph in doc.paragraphs:
    text += paragraph.text + "\n"

print(text)