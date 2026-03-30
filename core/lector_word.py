from docx import Document

def leer_documento(archivo):
    """
    Lee un documento .docx y extrae bloques de texto de párrafos y tablas.
    
    Args:
        archivo: Archivo .docx subido.
    
    Returns:
        Lista de diccionarios con 'parrafo' (índice) y 'texto'.
    """
    doc = Document(archivo)
    
    bloques = []
    parrafo_idx = 0
    
    # Leer párrafos
    for p in doc.paragraphs:
        texto = p.text.strip()
        if texto:
            bloques.append({
                "parrafo": parrafo_idx,
                "texto": texto
            })
            parrafo_idx += 1
    
    # Leer tablas
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                texto = cell.text.strip()
                if texto:
                    bloques.append({
                        "parrafo": parrafo_idx,
                        "texto": texto
                    })
                    parrafo_idx += 1
    
    return bloques