"""
detector.py

Hybrid PII Detector

Uses:
1. Presidio
2. spaCy (PERSON detection)
3. Regex

Detects only assignment-required PII.
"""

import re
import spacy
from presidio_analyzer import AnalyzerEngine

# ----------------------------------------
# Models
# ----------------------------------------

analyzer = AnalyzerEngine()

nlp = spacy.load("en_core_web_sm")

# ----------------------------------------
# Regex Patterns
# ----------------------------------------

PAN_REGEX = r"\b[A-Z]{5}[0-9]{4}[A-Z]\b"

AADHAAR_REGEX = r"\b\d{4}\s\d{4}\s\d{4}\b"

COMPANY_REGEX = (
    r"\b[A-Z][A-Za-z0-9&.,()' -]{2,}"
    r"(?:Limited|Ltd|Private Limited|Pvt\.? Ltd\.?|LLP|Inc|Corporation|Company)\b"
)

ADDRESS_REGEX = (
    r"\d{1,5}[^,\n]{0,120}"
    r"(Road|Rd|Street|St|Lane|Area|Nagar|Village|Sector|Block|"
    r"District|Pune|Mumbai|Delhi|India)"
)

# ----------------------------------------
# Ignore common false positives
# ----------------------------------------

IGNORE_PERSON = {
    "Red Herring",
    "Red Herring Prospectus",
    "Board",
    "Offer",
    "Company",
    "Government of India",
    "United States",
    "India",
}

# ----------------------------------------
# Helper
# ----------------------------------------

def regex_entities(pattern, text, entity_type):

    entities = []

    for match in re.finditer(pattern, text):

        entities.append({

            "type": entity_type,

            "text": match.group(),

            "start": match.start(),

            "end": match.end()

        })

    return entities


# ----------------------------------------
# Main
# ----------------------------------------

def detect_pii(text):

    entities = []

    # -----------------------------
    # Presidio
    # -----------------------------

    presidio_results = analyzer.analyze(

        text=text,

        language="en",

        entities=[

            "PERSON",

            "EMAIL_ADDRESS",

            "PHONE_NUMBER",

            "IP_ADDRESS",

            "US_SSN",

            "CREDIT_CARD",

            "DATE_TIME"

        ]

    )

    for result in presidio_results:

        entities.append({

            "type": result.entity_type,

            "text": text[result.start:result.end],

            "start": result.start,

            "end": result.end

        })

    # -----------------------------
    # spaCy PERSON
    # -----------------------------

    doc = nlp(text)

    for ent in doc.ents:

        if ent.label_ == "PERSON":

            value = ent.text.strip()

            if value in IGNORE_PERSON:
                continue

            entities.append({

                "type": "PERSON",

                "text": value,

                "start": ent.start_char,

                "end": ent.end_char

            })

    # -----------------------------
    # Regex
    # -----------------------------

    entities.extend(
        regex_entities(COMPANY_REGEX, text, "COMPANY")
    )

    entities.extend(
        regex_entities(ADDRESS_REGEX, text, "ADDRESS")
    )

    entities.extend(
        regex_entities(PAN_REGEX, text, "PAN")
    )

    entities.extend(
        regex_entities(AADHAAR_REGEX, text, "AADHAAR")
    )

    # -----------------------------
    # Remove duplicates
    # -----------------------------

    unique = {}

    for entity in entities:

        key = (
            entity["start"],
            entity["end"],
            entity["type"]
        )

        unique[key] = entity

    entities = list(unique.values())

    entities.sort(key=lambda x: x["start"])

    return entities