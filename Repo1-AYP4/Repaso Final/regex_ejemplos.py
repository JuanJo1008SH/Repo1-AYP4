import re

def extraer_numeros(texto): return re.findall(r"\d+", texto)
def validar_cuatro_digitos(texto): return re.fullmatch(r"\d{4}", texto) is not None
def validar_telefono(texto): return re.fullmatch(r"\d{10}", texto) is not None
def validar_usuario(texto): return re.fullmatch(r"[A-Za-z]\w*", texto) is not None
def extraer_correos(texto):
    # Patrón didáctico; no cubre toda la especificación de correo.
    return re.findall(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", texto)
def normalizar_espacios(texto): return re.sub(r"\s+", " ", texto).strip()
