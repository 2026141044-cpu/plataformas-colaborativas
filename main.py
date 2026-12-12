"""Calculadora sencilla para practicar Git y pruebas automatizadas."""


def validar_medida(valor: float, nombre: str) -> float:
    """Valida que una medida sea un número positivo."""
    try:
        numero = float(valor)
    except (TypeError, ValueError):
        raise ValueError(f"{nombre} debe ser un número.")
    if numero <= 0:
        raise ValueError(f"{nombre} debe ser mayor que cero.")
    return numero


def calcular_area(base: float, altura: float) -> float:
    """Calcula el área de un rectángulo."""
    base = validar_medida(base, "La base")
    altura = validar_medida(altura, "La altura")
    return base * altura


def calcular_perimetro(base: float, altura: float) -> float:
    """Calcula el perímetro de un rectángulo."""
    base = validar_medida(base, "La base")
    altura = validar_medida(altura, "La altura")
    return 2 * (base + altura)


def main() -> None:
    print("=== Calculadora de rectángulo ===")
    try:
        base = float(input("Ingrese la base: "))
        altura = float(input("Ingrese la altura: "))
        print(f"Área: {calcular_area(base, altura):.2f}")
        print(f"Perímetro: {calcular_perimetro(base, altura):.2f}")
    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
