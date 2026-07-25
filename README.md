# PII Redaction Tool

## Overview

The **PII Redaction Tool** automatically detects and replaces Personally Identifiable Information (PII) in Microsoft Word (`.docx`) documents with realistic fake values while preserving the document's formatting.

The project was developed to redact sensitive information from a **Red Herring Prospectus (RHP)** document. It replaces confidential information with synthetic data instead of simply masking or deleting it, ensuring that the document remains readable and useful for testing or sharing.

---

## Features

The tool detects and replaces the following PII types:

- Full Names
- Email Addresses
- Phone Numbers
- Company Names
- Physical/Mailing Addresses
- Social Security Numbers (SSNs)
- Credit Card Numbers
- PAN Numbers
- Aadhaar Numbers
- IP Addresses
- Dates of Birth / Date-Time entities

Each detected entity is consistently replaced with the same fake value throughout the document.

---

## Approach

This project uses a **hybrid PII detection strategy**.

### 1. Microsoft Presidio

Presidio is used to detect common structured PII such as:

- Person Names
- Email Addresses
- Phone Numbers
- Credit Card Numbers
- SSNs
- IP Addresses
- Date/Time Entities

### 2. spaCy Named Entity Recognition (NER)

spaCy is used as an additional layer for detecting person names that may not be identified by Presidio.

### 3. Regular Expressions (Regex)

Custom regex patterns are used for detecting:

- Company Names
- PAN Numbers
- Aadhaar Numbers
- Physical Addresses

### 4. Fake Data Generation

The **Faker** library generates realistic replacement values.

Examples:

| Original                                  | Redacted                                                      |
| ----------------------------------------- | ------------------------------------------------------------- |
| Rashi Patil                               | Ananya Sharma                                                 |
| [rashi@gmail.com](mailto:rashi@gmail.com) | [ananya.sharma@example.com](mailto:ananya.sharma@example.com) |
| +91 9876543210                            | +91 8765432109                                                |
| ABC Technologies Pvt Ltd                  | XYZ Solutions Pvt Ltd                                         |

The same original value is always replaced with the same fake value throughout the document.

---

## Project Structure

```
PII-Redaction/
│
├── input/
│   └── Red Herring Prospectus.docx
│
├── output/
│   └── Red_Herring_Prospectus_Redacted.docx
│
├── src/
│   ├── detector.py
│   ├── replacer.py
│   ├── redact.py
│   ├── evaluator.py
│   └── utils.py
│
├── README.md
├── requirements.txt
└── evaluation_report.md
```

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd PII-Redaction
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Download the spaCy English model:

```bash
python -m spacy download en_core_web_sm
```

---

## Running the Project

Place the input document inside the **input/** folder.

Run:

```bash
python src/redact.py
```

The redacted document will be generated in:

```
output/
```

---

## Evaluation

The project is evaluated using:

- Precision
- Recall
- Accuracy

The evaluation script reports how effectively the system detects and replaces the required PII entities while minimizing false positives.

---

## Libraries Used

- Python 3.x
- Microsoft Presidio
- spaCy
- Faker
- python-docx
- Regular Expressions (re)

---

## Limitations

- Some uncommon names or organization names may not be detected by the underlying Named Entity Recognition (NER) models.
- Address detection is regex-based and may not capture every address format.
- Detection quality depends on the capabilities of Presidio and spaCy and may vary for highly specialized legal or financial documents.
- The tool is designed for `.docx` documents and does not currently support PDFs or scanned images.

---

## Future Improvements

- Support PDF documents.
- OCR support for scanned documents.
- Train a custom NER model for improved detection of Indian names and legal entities.
- Export a CSV audit log containing original and replacement mappings.
- Add configurable PII types through a settings file.

---

## Author

**Bharti**

B.Tech, Electrical Engineering

National Institute of Technology Agartala
