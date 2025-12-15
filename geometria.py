# geometria.py

import math


def area_cuadrado(lado):
    return lado ** 2


def area_rectangulo(base, altura):
    return base * altura


def area_triangulo(base, altura):
    return (base * altura) / 2


def area_circulo(radio):
    return math.pi * radio ** 2
