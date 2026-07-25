"""
redact.py

Main Program

Reads the document
↓

Detects PII

↓

Replaces PII

↓

Writes Redacted Document
"""

import os

from docx import Document

from detector import detect_pii
from replacer import replace_entities

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_FILE = os.path.join(
    BASE_DIR,
    "input",
    "Red Herring Prospectus.docx"
)

OUTPUT_FILE = os.path.join(
    BASE_DIR,
    "output",
    "Red_Herring_Prospectus_Redacted.docx"
)


def process_paragraph(paragraph):

    if paragraph.text.strip() == "":
        return

    entities = detect_pii(paragraph.text)

    if len(entities) == 0:
        return

    paragraph.text = replace_entities(
        paragraph.text,
        entities
    )


def process_tables(document):

    for table in document.tables:

        for row in table.rows:

            for cell in row.cells:

                entities = detect_pii(cell.text)

                if len(entities):

                    cell.text = replace_entities(
                        cell.text,
                        entities
                    )


def main():

    print("=" * 60)
    print("Loading document...")
    print("=" * 60)


    print("INPUT FILE:", INPUT_FILE)
    print("Exists:", os.path.exists(INPUT_FILE))

    document = Document(INPUT_FILE)

    print("Done.\n")

    print("=" * 60)
    print("Processing Paragraphs...")
    print("=" * 60)

    for paragraph in document.paragraphs:

        process_paragraph(paragraph)

    print("Paragraphs Complete.\n")

    print("=" * 60)
    print("Processing Tables...")
    print("=" * 60)

    process_tables(document)

    print("Tables Complete.\n")

    print("=" * 60)
    print("Saving...")
    print("=" * 60)

    document.save(OUTPUT_FILE)

    print(f"Saved to:\n{OUTPUT_FILE}")

    print("\nFinished Successfully.")


if __name__ == "__main__":
    main()