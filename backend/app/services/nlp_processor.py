
import spacy

# Load the English NLP model
nlp = spacy.load("en_core_web_sm")


def extract_named_entities(text: str):

    # Process resume text
    doc = nlp(text)

    entities = []

    # Identify named entities
    for entity in doc.ents:

        entities.append({
            "text": entity.text,
            "label": entity.label_,
            "description": spacy.explain(entity.label_)
        })

    return entities
