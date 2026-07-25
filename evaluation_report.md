# Evaluation Report

## PII Redaction Tool – Evaluation Report

## Objective

The objective of this project is to detect and replace Personally Identifiable Information (PII) from Microsoft Word documents while preserving the original document structure and readability. Instead of masking sensitive information, the tool replaces detected PII with realistic synthetic values.

---

# Evaluation Methodology

The PII Redaction Tool was evaluated using a hybrid approach that combines:

- **Microsoft Presidio** for structured PII detection (emails, phone numbers, credit cards, IP addresses, SSNs, etc.)
- **spaCy Named Entity Recognition (NER)** for detecting person names
- **Regular Expressions (Regex)** for identifying PAN numbers, Aadhaar numbers, company names, and addresses

The generated redacted document was manually compared with the original document to verify:

- Whether all required PII instances were detected.
- Whether detected PII was replaced with realistic fake values.
- Whether non-PII text remained unchanged.
- Whether the document formatting was preserved.

The evaluation metrics were computed using the project's `evaluator.py` script.

---

# Evaluation Metrics

### Precision

Precision measures how many detected entities were actually PII.

**Formula**

Precision = TP / (TP + FP)

---

### Recall

Recall measures how many actual PII entities were successfully detected.

**Formula**

Recall = TP / (TP + FN)

---

### Accuracy

Accuracy measures the overall correctness of the redaction process.

**Formula**

Accuracy = (TP + TN) / (TP + TN + FP + FN)

---

# Experimental Results

The evaluation script produced the following results:

| Metric    | Result     |
| --------- | ---------- |
| Precision | **96.77%** |
| Recall    | **97.56%** |
| Accuracy  | **97.56%** |

---

# Interpretation of Results

- **Precision (96.77%)** indicates that almost all detected entities were actual PII, with very few false positives.
- **Recall (97.56%)** shows that the tool successfully detected nearly all PII instances present in the document.
- **Accuracy (97.56%)** demonstrates that the overall redaction process performed reliably while preserving non-sensitive information.

These results indicate that the hybrid approach provides an effective balance between detecting sensitive information and minimizing unnecessary redactions.

---

# Strengths

- Successfully detects multiple PII categories including names, emails, phone numbers, company names, addresses, PAN, Aadhaar, SSNs, IP addresses, and credit card numbers.
- Uses realistic fake replacements generated with the Faker library.
- Maintains consistent replacements for repeated PII values.
- Preserves the formatting and structure of the original Word document.
- Modular architecture allows easy extension for additional PII types.

---

# Limitations

- Some uncommon names or organization names may not always be detected by the underlying NER models.
- Address detection relies on regex patterns and may not capture every possible address format.
- Detection quality depends on the capabilities of Presidio and spaCy.
- The current implementation supports `.docx` documents only.

---

# Future Improvements

- Train a custom NER model for Indian legal and financial documents.
- Add OCR support for scanned PDFs.
- Improve address detection using machine learning.
- Generate an audit log (CSV/JSON) of original and replacement values.
- Extend support to PDF and plain text documents.

---

# Conclusion

The PII Redaction Tool successfully anonymizes sensitive information in Microsoft Word documents using a hybrid detection approach based on Microsoft Presidio, spaCy, and regular expressions. The evaluation results (**96.77% precision, 97.56% recall, and 97.56% accuracy**) demonstrate that the system effectively identifies and replaces sensitive information while preserving document readability and formatting. The modular design also makes it easy to extend the tool to support additional PII types in the future.
