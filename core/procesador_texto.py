import re

def tokenizar(texto):
    """
    Tokeniza el texto: convierte a minúsculas, elimina puntuación y divide en palabras.
    
    Args:
        texto (str): Texto a tokenizar.
    
    Returns:
        list: Lista de tokens.
    """
    texto = texto.lower()
    texto = re.sub(r'[^\w\s]', '', texto)  # Elimina puntuación
    texto = re.sub(r'\d+', '', texto)  # Elimina números
    return [token for token in texto.split() if token]