from pathlib import Path
from pypdf import PdfReader, PdfWriter
from pypdf.errors import DependencyError


input_pdf = Path("/Users/guntingmardiansyah/Documents/GIZ tender/04.10018102-PriceSchedule.pdf")
output_pdf = Path("siUdin.pdf")

# Fill this only if the source PDF already has a password.
input_password = ""

# Password for the new protected PDF.
output_password = "treeo2026"

if not input_pdf.is_file():
    raise FileNotFoundError(f"Input PDF was not found: {input_pdf}")

# Baca PDF
try:
    reader = PdfReader(input_pdf)
except DependencyError as exc:
    raise RuntimeError(
        "The input PDF uses AES encryption. Install the crypto extra with "
        "`python -m pip install 'pypdf[crypto]'`, then run this script again."
    ) from exc

if reader.is_encrypted and input_password:
    decrypt_result = reader.decrypt(input_password)
    if decrypt_result == 0:
        raise ValueError("The input PDF password is incorrect.")

# Buat writer baru
writer = PdfWriter()

for page in reader.pages:
    writer.add_page(page)

writer.encrypt(output_password)

with open(output_pdf, "wb") as f:
    writer.write(f)

print(f"PDF PDF Jadi berhasil nampa: {output_pdf}")
