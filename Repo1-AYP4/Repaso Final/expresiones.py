"""Conversión infija-postfija y evaluación (números y + - * / ^)."""
import re
PREC = {"u-": 4, "^": 3, "*": 2, "/": 2, "+": 1, "-": 1}
DERECHA = {"^", "u-"}

def tokenizar(expr):
    limpio = expr.replace(" ", "")
    tokens = re.findall(r"\d+(?:\.\d+)?|[()+*/^-]", limpio)
    if "".join(tokens) != limpio: raise ValueError("carácter no permitido")
    return tokens

def infija_a_postfija(expr):
    salida, pila, anterior = [], [], None
    for t in tokenizar(expr):
        if re.fullmatch(r"\d+(?:\.\d+)?", t): salida.append(t)
        elif t == "(": pila.append(t)
        elif t == ")":
            while pila and pila[-1] != "(": salida.append(pila.pop())
            if not pila: raise ValueError("paréntesis desbalanceados")
            pila.pop()
        else:
            op = "u-" if t == "-" and (anterior is None or anterior in "(+-*/^") else t
            while pila and pila[-1] != "(":
                cima = pila[-1]
                if PREC[cima] > PREC[op] or (PREC[cima] == PREC[op] and op not in DERECHA):
                    salida.append(pila.pop())
                else: break
            pila.append(op)
        anterior = t
    while pila:
        if pila[-1] == "(": raise ValueError("paréntesis desbalanceados")
        salida.append(pila.pop())
    return " ".join(salida)

def evaluar_postfija(expr):
    pila = []
    for t in expr.split():
        if re.fullmatch(r"\d+(?:\.\d+)?", t):
            pila.append(float(t) if "." in t else int(t))
        elif t == "u-":
            if not pila: raise ValueError("faltan operandos")
            pila.append(-pila.pop())
        else:
            if len(pila) < 2: raise ValueError("faltan operandos")
            b, a = pila.pop(), pila.pop()
            if t == "+": pila.append(a+b)
            elif t == "-": pila.append(a-b)
            elif t == "*": pila.append(a*b)
            elif t == "/": pila.append(a/b)
            elif t == "^": pila.append(a**b)
            else: raise ValueError("operador desconocido")
    if len(pila) != 1: raise ValueError("expresión inválida")
    return pila[0]

def evaluar_infija(expr): return evaluar_postfija(infija_a_postfija(expr))
