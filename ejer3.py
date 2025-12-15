from abc import ABC, abstractmethod
import math

class Figura(ABC):

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimetro(self):
        pass

class Rectangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

    def perimetro(self):
        return 2 * (self.base + self.altura)

    def __str__(self):
        return f"Rectángulo (base={self.base}, altura={self.altura})"



class Triangulo(Figura):
    def __init__(self, lado):
        self.lado = lado

    def area(self):
        return (math.sqrt(3) / 4) * self.lado ** 2

    def perimetro(self):
        return 3 * self.lado

    def __str__(self):
        return f"Triángulo (lado={self.lado})"

class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return math.pi * self.radio ** 2

    def perimetro(self):
        return 2 * math.pi * self.radio

    def __str__(self):
        return f"Círculo (radio={self.radio})"


figuras = [
    Rectangulo(4, 5),
    Triangulo(6),
    Circulo(3)
]

print("FIGURAS GEOMÉTRICAS\n")

for f in figuras:
    print(f)
    print(f"Área: {f.area():.2f}")
    print(f"Perímetro: {f.perimetro():.2f}")

