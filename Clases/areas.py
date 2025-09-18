import math

class Areas:
    def __init__(self):
        pass

    def area_triangulo(self, base: float, altura: float) -> float:
        """Calcula el área de un triángulo"""
        return (base * altura) / 2

    def area_rectangulo(self, base: float, altura: float) -> float:
        """Calcula el área de un rectángulo"""
        return base * altura


    def leer_datos_triangulo(self):
        base = float(input("Ingrese la base del triángulo: "))
        altura = float(input("Ingrese la altura del triángulo: "))
        return self.area_triangulo(base, altura)

    def leer_datos_rectangulo(self):
        base = float(input("Ingrese la base del rectángulo: "))
        altura = float(input("Ingrese la altura del rectángulo: "))
        return self.area_rectangulo(base, altura)
