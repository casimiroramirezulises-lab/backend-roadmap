def saludar(nombre: str, objetivo: str) -> str:
    return f"hola {nombre}, iniciando camino hacia: {objetivo}"

if __name__ == "__main__":
    mensaje = saludar("Ulises", "Backend Developer")
    print(mensaje)