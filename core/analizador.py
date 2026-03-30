from collections import defaultdict, Counter
from typing import Dict, List, Tuple, Any
from core.lector_word import leer_documento
from core.procesador_texto import tokenizar
from nlp.lematizador import lematizar

def analizar(archivo) -> Dict[str, Any]:
    """
    Analiza el documento para encontrar palabras repetidas, agrupaciones por raíz y estadísticas generales.
    
    Args:
        archivo: Archivo .docx.
    
    Returns:
        Diccionario con resultados del análisis.
    """
    bloques = leer_documento(archivo)
    
    palabras: Dict[str, List[Tuple[int, int]]] = defaultdict(list)
    lemmas: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
    all_tokens = []
    
    for bloque in bloques:
        p_id = bloque["parrafo"]
        texto = bloque["texto"]
        
        # Palabras normales
        tokens = tokenizar(texto)
        all_tokens.extend(tokens)
        for i, t in enumerate(tokens):
            palabras[t].append((p_id, i))
        
        # Lemmas
        datos_lemma = lematizar(texto)
        for i, item in enumerate(datos_lemma):
            lemmas[item["lemma"]].append({
                "palabra": item["palabra"],
                "parrafo": p_id,
                "posicion": i
            })
    
    # Estadísticas generales
    total_palabras = len(all_tokens)
    palabras_unicas = len(set(all_tokens))
    frecuencia_palabras = Counter(all_tokens)
    
    # Filtrar repetidas (más de una aparición)
    repetidas = {k: {"count": len(v), "positions": v} for k, v in palabras.items() if len(v) > 1}
    
    # Filtrar raíces con variantes
    por_raiz = {}
    for lemma, apariciones in lemmas.items():
        variantes = set(a["palabra"] for a in apariciones)
        if len(variantes) > 1:
            por_raiz[lemma] = {"variantes": list(variantes), "apariciones": apariciones}
    
    return {
        "total_palabras": total_palabras,
        "palabras_unicas": palabras_unicas,
        "frecuencia_palabras": frecuencia_palabras,
        "repetidas": repetidas,
        "por_raiz": por_raiz
    }