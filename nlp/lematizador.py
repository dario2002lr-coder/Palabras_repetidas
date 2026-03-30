import spacy

# Cargar el modelo de spaCy para español
nlp = spacy.load("es_core_news_sm")

def lematizar(texto):
    """
    Lematiza el texto usando spaCy.
    
    Args:
        texto (str): Texto a lematizar.
    
    Returns:
        list: Lista de diccionarios con 'palabra' y 'lemma'.
    """
    doc = nlp(texto)
    
    resultado = []
    for token in doc:
        if token.is_alpha:  # Solo palabras alfabéticas
            resultado.append({
                "palabra": token.text.lower(),
                "lemma": token.lemma_.lower()
            })
    
    return resultado