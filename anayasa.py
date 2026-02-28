import io
from urllib.request import Request, urlopen
import pdfplumber
import re

madde = input("Kaçıncı madde: ")

if int(madde) > 177:
    print("Anayasada 177 madde var! ")

search = "Madde" + madde

def get_pdf_from_url(url):
    remote_file = urlopen(Request(url)).read()
    memory_file = io.BytesIO(remote_file)
    pdf_file = pdfplumber.open(memory_file)
    return pdf_file
url = "https://www.icisleri.gov.tr/kurumlar/"
url += "icisleri.gov.tr/IcSite/illeridaresi/Mevzuat/Kanunlar/Anayasa.pdf"
pdf = get_pdf_from_url(url)

num =pdf.pages
result = ""

for n in range(0, len(num)):
    page = pdf.pages[n]
    page_text = page.extract_text().strip()
    if search in page_text:
        splitted = page_text.split("\n")
        i = 0
        found = False
        while i < len(splitted):
            if search in splitted[i]:
                result += splitted[i] + "\n"
                found = True
            elif "Madde" in splitted[i] and found:
                break
            elif len(splitted[i].strip()) == 0 and found:
                break
            elif splitted[i].strip().isnumeric():
                i += 1
                continue
            elif found:
                result += splitted[i] + "\n"
            i += 1
        break
print(result)

