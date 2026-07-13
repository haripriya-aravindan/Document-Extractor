import os
import pandas as pd
import pdfplumber
from logger import get_logger

logger = get_logger(__name__)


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
    
    logger.info("Opening PDF: %s", filepath)
    
    rows = []
    extracted_text = []

    with pdfplumber.open(filepath) as pdf:
        
        logger.info("PDF opened successfully")
        logger.info("Total pages: %d", len(pdf.pages))
        
        for page_number, page in enumerate(pdf.pages, start=1):

            logger.info("Processing page %d", page_number)
            table = page.extract_table()

            if table:
                logger.info("Table found on page %d (%d rows)",page_number,len(table))
                rows.extend(table)

            text = page.extract_text()
            if text:
                logger.debug("Text extracted from page %d", page_number)
                extracted_text.append(text)
    
    logger.info("Total extracted table rows: %d", len(rows))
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
    
    logger.warning("No tables found. Falling back to text extraction.")
    full_text = "\n".join(extracted_text)

    if full_text.strip():
        lines = [line.strip() for line in full_text.split("\n") if line.strip()]
        df = pd.DataFrame({"Text": lines})
        return df
    
    logger.error("No readable content found in PDF")
    raise ValueError("No readable content found in PDF")


def load_dataset(filepath):
    logger.info("Loading file: %s", filepath)
    extension = os.path.splitext(filepath)[1].lower()

    if extension == ".csv":
        logger.info("Detected CSV file")
        df = pd.read_csv(filepath)

    elif extension == ".xlsx":
        logger.info("Detected Excel file")
        df = pd.read_excel(filepath)

    elif extension == ".pdf":
        logger.info("Detected PDF file")
        df = load_pdf_dataset(filepath)

    else:
        raise ValueError(f"Unsupported file format: {extension}")
    
    logger.info("Dataset loaded successfully")
    logger.info("Rows: %d | Columns: %d", df.shape[0], df.shape[1])
    return df