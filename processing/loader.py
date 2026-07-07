import os
import pandas as pd
import pdfplumber


def looks_like_header(row):
    if not row:
        return False

    text_cells = 0

    for cell in row:
        if cell is None:
            continue

        cell = str(cell).strip()
        cleaned = cell.replace(",", "").replace(".", "", 1)

        if not cleaned.isdigit():
            text_cells += 1

    return text_cells >= len(row) / 2


def load_pdf_dataset(filepath):
    rows = []
    extracted_text = []

    with pdfplumber.open(filepath) as pdf:
        for page in pdf.pages:
            table = page.extract_table()

            if table:
                rows.extend(table)

            text = page.extract_text()
            if text:
                extracted_text.append(text)

    rows = [row for row in rows  if any(cell is not None and str(cell).strip() != "" for cell in row)]

    if rows:
        first_row = rows[0]

        if looks_like_header(first_row):
            header = first_row
            data = rows[1:]
        else:
            header = [f"Column_{i+1}" for i in range(len(first_row))]
            data = rows

        df = pd.DataFrame(data, columns=header)
        return df

    full_text = "\n".join(extracted_text)

    if full_text.strip():
        lines = [line.strip() for line in full_text.split("\n") if line.strip()]
        df = pd.DataFrame({"Text": lines})
        return df

    raise ValueError("No readable content found in PDF")


def load_dataset(filepath):
    extension = os.path.splitext(filepath)[1].lower()

    if extension == ".csv":
        df = pd.read_csv(filepath)

    elif extension == ".xlsx":
        df = pd.read_excel(filepath)

    elif extension == ".pdf":
        df = load_pdf_dataset(filepath)

    else:
        raise ValueError(f"Unsupported file format: {extension}")

    return df