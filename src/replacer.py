"""
replacer.py

Generates fake replacements for detected PII.
"""

import random
import string
from faker import Faker

fake = Faker("en_IN")

# Stores original -> fake mapping
replacement_map = {}


# ---------------------------------------------------
# Fake Generators
# ---------------------------------------------------

def fake_pan():
    letters = "".join(random.choices(string.ascii_uppercase, k=5))
    digits = "".join(random.choices(string.digits, k=4))
    last = random.choice(string.ascii_uppercase)
    return letters + digits + last


def fake_aadhaar():
    return (
        f"{random.randint(1000,9999)} "
        f"{random.randint(1000,9999)} "
        f"{random.randint(1000,9999)}"
    )


def fake_phone():
    return "+91 " + str(random.randint(7000000000, 9999999999))


def fake_email(name=None):

    if name:

        username = (
            name.lower()
            .replace(" ", ".")
            .replace(",", "")
        )

        return username + "@example.com"

    return fake.email()


# ---------------------------------------------------
# Main
# ---------------------------------------------------

def get_fake_value(entity):

    entity_type = entity["type"].upper()

    original = entity["text"]

    if original in replacement_map:
        return replacement_map[original]

    # ------------------------------------
    # PERSON
    # ------------------------------------

    if entity_type == "PERSON":

        fake_value = fake.name()

    # ------------------------------------
    # EMAIL
    # ------------------------------------

    elif entity_type == "EMAIL_ADDRESS":

        fake_value = fake_email()

    # ------------------------------------
    # PHONE
    # ------------------------------------

    elif entity_type == "PHONE_NUMBER":

        fake_value = fake_phone()

    # ------------------------------------
    # COMPANY
    # ------------------------------------

    elif entity_type == "COMPANY":

        fake_value = fake.company()

    # ------------------------------------
    # ADDRESS
    # ------------------------------------

    elif entity_type == "ADDRESS":

        fake_value = (
            fake.address()
            .replace("\n", ", ")
        )

    # ------------------------------------
    # CREDIT CARD
    # ------------------------------------

    elif entity_type == "CREDIT_CARD":

        fake_value = fake.credit_card_number()

    # ------------------------------------
    # SSN
    # ------------------------------------

    elif entity_type == "US_SSN":

        fake_value = fake.ssn()

    # ------------------------------------
    # DATE
    # ------------------------------------

    elif entity_type in [
        "DATE",
        "DATE_TIME"
    ]:

        fake_value = str(
            fake.date_of_birth()
        )

    # ------------------------------------
    # IP
    # ------------------------------------

    elif entity_type == "IP_ADDRESS":

        fake_value = fake.ipv4()

    # ------------------------------------
    # PAN
    # ------------------------------------

    elif entity_type == "PAN":

        fake_value = fake_pan()

    # ------------------------------------
    # AADHAAR
    # ------------------------------------

    elif entity_type == "AADHAAR":

        fake_value = fake_aadhaar()

    # ------------------------------------
    # DEFAULT
    # ------------------------------------

    else:
        fake_value = original

    replacement_map[original] = fake_value

    return fake_value


# ---------------------------------------------------
# Replace
# ---------------------------------------------------

def replace_entities(text, entities):

    entities = sorted(
        entities,
        key=lambda x: x["start"],
        reverse=True
    )

    for entity in entities:

        replacement = get_fake_value(entity)

        text = (
            text[:entity["start"]]
            + replacement
            + text[entity["end"]:]
        )

    return text


# ---------------------------------------------------

def get_mapping():

    return replacement_map