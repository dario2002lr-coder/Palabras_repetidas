# Analizador de Documentos Word

Esta aplicación de Streamlit analiza archivos .docx para identificar palabras repetidas, agrupaciones por raíz léxica y estadísticas generales del texto.

## Características

- **Análisis de palabras repetidas**: Identifica palabras que aparecen más de una vez con sus posiciones.
- **Agrupación por raíces**: Encuentra palabras con la misma raíz (usando lematización con spaCy).
- **Estadísticas generales**: Muestra el total de palabras, palabras únicas y un gráfico de las más frecuentes.
- **Interfaz amigable**: Usa Streamlit para una experiencia web intuitiva.

## Instalación

1. Clona o descarga el repositorio.
2. Crea un entorno virtual: `python -m venv venv`
3. Activa el entorno: `.\venv\Scripts\Activate.ps1` (Windows)
4. Instala las dependencias: `pip install -r requirements.txt`

## Uso

Ejecuta la aplicación con: `streamlit run app.py`

Sube un archivo .docx y explora los resultados.

## Dependencias

- streamlit
- python-docx
- spacy
- es_core_news_sm (modelo de spaCy para español)