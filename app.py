import streamlit as st
import pandas as pd
from core.analizador import analizar

st.title("Analizador de Documentos Word")
st.markdown("Sube un archivo .docx para analizar palabras repetidas, raíces comunes y estadísticas generales.")

archivo = st.file_uploader("Sube un archivo .docx", type=["docx"])

if archivo is not None:
    with st.spinner("Analizando el documento..."):
        try:
            resultados = analizar(archivo)
            
            # Estadísticas generales
            st.header("Estadísticas Generales")
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Total de Palabras", resultados["total_palabras"])
            with col2:
                st.metric("Palabras Únicas", resultados["palabras_unicas"])
            
            # Palabras más frecuentes
            st.subheader("Palabras Más Frecuentes")
            freq_df = pd.DataFrame(resultados["frecuencia_palabras"].most_common(10), columns=["Palabra", "Frecuencia"])
            st.bar_chart(freq_df.set_index("Palabra"))
            
            # Palabras repetidas
            st.header("Palabras Repetidas")
            if resultados["repetidas"]:
                repetidas_df = pd.DataFrame([
                    {"Palabra": k, "Conteo": v["count"], "Posiciones": v["positions"]}
                    for k, v in resultados["repetidas"].items()
                ])
                st.dataframe(repetidas_df)
            else:
                st.write("No se encontraron palabras repetidas.")
            
            # Agrupaciones por raíz
            st.header("Palabras con la Misma Raíz")
            if resultados["por_raiz"]:
                for lemma, data in resultados["por_raiz"].items():
                    with st.expander(f"Raíz: {lemma}"):
                        st.write(f"Variantes: {', '.join(data['variantes'])}")
                        apariciones_df = pd.DataFrame(data["apariciones"])
                        st.dataframe(apariciones_df)
            else:
                st.write("No se encontraron raíces con variantes.")
        
        except Exception as e:
            st.error(f"Error al analizar el documento: {str(e)}")
else:
    st.info("Por favor, sube un archivo .docx para comenzar el análisis.")