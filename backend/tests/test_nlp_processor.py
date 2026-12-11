
from app.services.nlp_processor import extract_named_entities


def test_extract_person_entity():
    result = extract_named_entities(
        "John works at Microsoft in Hyderabad."
    )

    people = [
        entity["text"]
        for entity in result
        if entity["label"] == "PERSON"
    ]

    assert "John" in people


def test_extract_organization_entity():
    result = extract_named_entities(
        "John works at Microsoft in Hyderabad."
    )

    organizations = [
        entity["text"]
        for entity in result
        if entity["label"] == "ORG"
    ]

    assert "Microsoft" in organizations


def test_extract_location_entity():
    result = extract_named_entities(
        "John works at Microsoft in Hyderabad."
    )

    locations = [
        entity["text"]
        for entity in result
        if entity["label"] == "GPE"
    ]

    assert "Hyderabad" in locations
