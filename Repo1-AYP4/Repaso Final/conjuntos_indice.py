def union(a,b): return set(a)|set(b)
def interseccion(a,b): return set(a)&set(b)
def diferencia(a,b): return set(a)-set(b)
def diferencia_simetrica(a,b): return set(a)^set(b)

def construir_indice(documentos):
    """documentos={id:texto}; índice={término:set(ids)}. Tokenización simple."""
    indice={}
    for id_doc,texto in documentos.items():
        for palabra in texto.lower().split():
            palabra=palabra.strip(".,;:!?()[]{}")
            if palabra: indice.setdefault(palabra,set()).add(id_doc)
    return indice

def consulta_and(a,b): return set(a)&set(b)
def consulta_or(a,b): return set(a)|set(b)
def consulta_not(a,universo): return set(universo)-set(a)
def python_and_not_java(indice): return indice.get("python",set())-indice.get("java",set())
