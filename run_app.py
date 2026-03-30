import subprocess, sys, os, webbrowser, time
from multiprocessing import freeze_support

def esperar_streamlit(url, intentos=20, intervalo=1):
    """Espera hasta que Streamlit responda antes de abrir el navegador."""
    import urllib.request
    for _ in range(intentos):
        try:
            urllib.request.urlopen(url, timeout=1)
            return True
        except:
            time.sleep(intervalo)
    return False

def main():
    base_path = os.path.dirname(os.path.abspath(sys.executable if getattr(sys, 'frozen', False) else __file__))
    archivo_app = os.path.join(base_path, "app.py")
    port = "8501"
    url = f"http://localhost:{port}"

    env = os.environ.copy()
    env['STREAMLIT_SERVER_HEADLESS'] = 'true'
    env['STREAMLIT_SERVER_RUN_ON_SAVE'] = 'false'
    env['STREAMLIT_CLIENT_SHOW_ERROR_DETAILS'] = 'false'
    env['STREAMLIT_LOGGER_LEVEL'] = 'error'
    env['PYTHONUNBUFFERED'] = '1'

    # Lanza Streamlit en segundo plano
    proceso = subprocess.Popen(
        [sys.executable, "-m", "streamlit", "run", archivo_app,
         "--server.port", port,
         "--server.runOnSave", "false",
         "--logger.level", "error"],
        cwd=base_path,
        env=env
    )

    # Espera a que el servidor esté listo y entonces abre el navegador (una sola vez)
    if esperar_streamlit(url):
        webbrowser.open(url)

    proceso.wait()

if __name__ == "__main__":
    freeze_support()  # Imprescindible para PyInstaller en Windows
    main()
