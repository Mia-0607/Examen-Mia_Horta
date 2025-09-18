import math

class Areas:
    def __init__(self):
        # Aquí podrías inicializar valores si fuera necesario
        pass

    def area_triangulo(self, base: float, altura: float) -> float:
        """Calcula el área de un triángulo"""
        return (base * altura) / 2

    def area_rectangulo(self, base: float, altura: float) -> float:
        """Calcula el área de un rectángulo"""
        return base * altura

    def area_circulo(self, radio: float) -> float:
        """Calcula el área de un círculo"""
        return math.pi * (radio ** 2)

    def leer_datos_triangulo(self):
        base = float(input("Ingrese la base del triángulo: "))
        altura = float(input("Ingrese la altura del triángulo: "))
        return self.area_triangulo(base, altura)

    def leer_datos_rectangulo(self):
        base = float(input("Ingrese la base del rectángulo: "))
        altura = float(input("Ingrese la altura del rectángulo: "))
        return self.area_rectangulo(base, altura)

    def leer_datos_circulo(self):
        radio = float(input("Ingrese el radio del círculo: "))
        return self.area_circulo(radio)
