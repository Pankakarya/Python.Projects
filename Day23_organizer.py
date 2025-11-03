import os, shutil

src = r"C:\Users\panka\Desktop\Python learning"

for fname in os.listdir(src):
    if fname.endswith(".pdf"):
        os.makedirs(os.path.join(src, "PDFs"), exist_ok=True)
        shutil.move(os.path.join(src, fname), os.path.join(src, "PDFs", fname))

print("Organized pdfs")
