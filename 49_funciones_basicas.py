def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b
def dividir(a, b):
    if b == 0:
        raise ValueError("El divisor no puede ser cero.")
    return a / b

if __name__ == "__main__":
    print("Operaciones:")
    resultado_1 = sumar(4, 7)
    print(f"Suma: {resultado_1}")
    resultado_2 = restar(100, 90)
    print(f"Resta: {resultado_2}")
    resultado_3 = multiplicar(5, 5)
    print(f"Multiplicación: {resultado_3}")



