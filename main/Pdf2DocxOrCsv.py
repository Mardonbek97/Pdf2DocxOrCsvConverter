# import tkinter as tk
# from tkinter import filedialog, messagebox
# from pdf2docx import Converter
# from docx import Document
# import pytesseract
# from PIL import Image
# from pdfminer.high_level import extract_text
# from PyPDF2 import PdfReader
# import os

# # WINDOWS USERS ONLY (yo'lni moslang)
# # pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


# def is_scanned_pdf(pdf_path):
#     reader = PdfReader(pdf_path)
#     page = reader.pages[0]
#     return "/XObject" in page.get_object()


# def convert_pdf_to_docx(pdf_path, output_path):
#     cv = Converter(pdf_path)
#     cv.convert(output_path, start=0, end=None)
#     cv.close()


# def convert_pdf_to_csv(pdf_path, output_path):
#     text = extract_text(pdf_path)
#     lines = text.split("\n")
#     with open(output_path, "w", encoding="utf-8") as f:
#         for line in lines:
#             f.write(line.replace("  ", ",") + "\n")


# def convert_scanned_pdf(pdf_path, output_docx):
#     doc = Document()
#     images = []

#     reader = PdfReader(pdf_path)
#     for page in reader.pages:
#         try:
#             xObject = page["/Resources"]["/XObject"].get_object()
#             for obj in xObject:
#                 if xObject[obj]["/Subtype"] == "/Image":
#                     size = (xObject[obj]["/Width"], xObject[obj]["/Height"])
#                     data = xObject[obj]._data
#                     img = Image.frombytes("RGB", size, data)
#                     images.append(img)
#         except:
#             pass

#     for img in images:
#         text = pytesseract.image_to_string(img, lang="eng+rus+uzb")
#         doc.add_paragraph(text)

#     doc.save(output_docx)


# def select_pdf():
#     file_path = filedialog.askopenfilename(filetypes=[("PDF Files", "*.pdf")])
#     entry_pdf.delete(0, tk.END)
#     entry_pdf.insert(0, file_path)


# def convert():
#     pdf_path = entry_pdf.get().strip()
#     option = format_var.get()

#     if not pdf_path:
#         messagebox.showerror("Error", "PDF file tanlang")
#         return

#     scanned = is_scanned_pdf(pdf_path)

#     base = os.path.splitext(pdf_path)[0]

#     if option == "docx":
#         output = base + ".docx"
#         if scanned:
#             convert_scanned_pdf(pdf_path, output)
#         else:
#             convert_pdf_to_docx(pdf_path, output)

#     elif option == "csv":
#         output = base + ".csv"
#         convert_pdf_to_csv(pdf_path, output)

#     messagebox.showinfo("Done", f"Fayl saqlandi:\n{output}")


# root = tk.Tk()
# root.title("PDF Converter (Layout Safe)")
# root.geometry("450x250")

# tk.Label(root, text="PDF File:").pack()
# entry_pdf = tk.Entry(root, width=50)
# entry_pdf.pack()

# tk.Button(root, text="Select PDF", command=select_pdf).pack()

# format_var = tk.StringVar(value="docx")
# tk.Radiobutton(root, text="DOCX", variable=format_var, value="docx").pack()
# tk.Radiobutton(root, text="CSV", variable=format_var, value="csv").pack()

# tk.Button(root, text="Convert", command=convert, bg="lightblue").pack(pady=10)

# root.mainloop()


# pip install pdf2docx
# pip install pdfminer.six
# pip install python-docx
# pip install pytesseract
# pip install pillow
# pip install PyPDF2

import tkinter as tk
from tkinter import filedialog, messagebox
from pdf2docx import Converter
from docx import Document
import pytesseract
from pdf2image import convert_from_path
from PyPDF2 import PdfReader
import os
import platform
import uuid
import sys

# ---------- WINDOWS USERS ----------
if platform.system() == "Windows":
    pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

ALLOWED_HOSTNAMES = ["WORK-PC"]   #"DESKTOP-KCJQBPT",

computer_name = os.getenv("COMPUTERNAME")

if computer_name not in ALLOWED_HOSTNAMES:
    messagebox.showinfo("OK", "Unauthorized device. Please Contact smardonbek9797@gmail.com!!!")
    try:
        root.destroy()  
    except:
        pass
    sys.exit(0)         



def is_scanned(pdf_path):
    reader = PdfReader(pdf_path)
    page = reader.pages[0]
    return "/XObject" in page.get_object()


def convert_text_pdf_to_docx(pdf_path, save_path):
    cv = Converter(pdf_path)
    cv.convert(save_path)
    cv.close()


def convert_scanned_pdf_to_docx(pdf_path, save_path, lang):
    images = convert_from_path(pdf_path)
    doc = Document()

    for img in images:
        text = pytesseract.image_to_string(img, lang=lang)
        doc.add_paragraph(text)

    doc.save(save_path)


def convert_pdf_to_csv(pdf_path, save_path, lang=None):
    reader = PdfReader(pdf_path)
    text = ""

    for page in reader.pages:
        t = page.extract_text()
        if t:
            text += t + "\n"

    with open(save_path, "w", encoding="utf-8") as f:
        for line in text.split("\n"):
            f.write(line.replace("  ", ",") + "\n")


def select_pdf():
    path = filedialog.askopenfilename(filetypes=[("PDF files", "*.pdf")])
    entry_pdf.delete(0, tk.END)
    entry_pdf.insert(0, path)


def convert():
    try:
        pdf = entry_pdf.get().strip()
        langs = entry_lang.get().strip()
        fmt = format_var.get()

        if not pdf:
            messagebox.showerror("Xato", "PDF was not choosen")
            return

        save_path = filedialog.asksaveasfilename(
            defaultextension=f".{fmt}",
            filetypes=[(fmt.upper(), f"*.{fmt}")]
        )

        if not save_path:
            return

        scanned = is_scanned(pdf)

        if fmt == "docx":
            if scanned:
                convert_scanned_pdf_to_docx(pdf, save_path, langs)
            else:
                convert_text_pdf_to_docx(pdf, save_path)

        elif fmt == "csv":
            convert_pdf_to_csv(pdf, save_path, langs)

        messagebox.showinfo("OK", f"Converted File:\n{save_path}")

    except Exception as e:
        messagebox.showerror("Error!", str(e))


# ---------- UI ----------
root = tk.Tk()
root.title("PDF Converter(Docx, Xlsx)")
root.geometry("520x300")


tk.Label(root, text="PDF fayl:").pack()
entry_pdf = tk.Entry(root, width=55)
entry_pdf.pack()

tk.Button(root, text="Choose file:", command=select_pdf).pack(pady=5)


tk.Label(root, text="Choose the which language includes the file(For example: eng+rus+esp):").pack()

entry_lang = tk.Entry(root, width=40)
entry_lang.insert(0, "eng+rus+uzb+tur+kaz")
entry_lang.pack(pady=5)


format_var = tk.StringVar(value="docx")

tk.Radiobutton(root, text="DOCX", variable=format_var, value="docx").pack()
tk.Radiobutton(root, text="CSV", variable=format_var, value="csv").pack()


tk.Button(root, text="CONVERT", bg="green", fg="white", command=convert).pack(pady=15)


root.mainloop()
