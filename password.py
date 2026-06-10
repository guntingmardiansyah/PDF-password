from pypdf import PdfReader, PdfWriter


input_pdf = "dokumen.pdf"

output_pdf = "dokumen_terproteksi.pdf"

# put password in here
password = "PasswordRahasia123"

# Baca PDF
reader = PdfReader(input_pdf)

# Buat writer baru
writer = PdfWriter()

for page in reader.pages:
    writer.add_page(page)

writer.encrypt(password)

with open(output_pdf, "wb") as f:
    writer.write(f)

print(f"PDF PDF Jadi berhasil nampa: {output_pdf}")