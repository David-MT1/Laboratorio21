class OperadorInvalidoError(Exception):
    pass


def calcular(operacion):
    try:
        operacion = operacion.replace(" ", "")

        for op in "+-*/":
            if op in operacion:
                partes = operacion.split(op)
                if len(partes) != 2:
                    raise ValueError("Formato inválido")
                num1_str, num2_str = partes
                operador = op
                break
        else:
            raise OperadorInvalidoError("Operador inválido")

        num1 = float(num1_str)
        num2 = float(num2_str)

        if operador == "+":
            return num1 + num2
        elif operador == "-":
            return num1 - num2
        elif operador == "*":
            return num1 * num2
        elif operador == "/":
            if num2 == 0:
                raise ZeroDivisionError
            return num1 / num2

    except ZeroDivisionError:
        print("Error: No se puede dividir entre cero.")
    except ValueError:
        print("Error: Valores inválidos.")
    except OperadorInvalidoError as e:
        print("Error:", e)


operacion = input("Ingresa una operación: ")
resultado = calcular(operacion)

if resultado is not None:
    print("Resultado:", resultado)
