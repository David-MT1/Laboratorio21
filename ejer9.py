import time
import random
import threading
import asyncio
import multiprocessing

def consulta_db(nombre):
    tiempo = random.randint(1, 5)
    print(f"{nombre} inicia ({tiempo}s)")
    time.sleep(tiempo)
    print(f"{nombre} termina")

def secuencial():
    inicio = time.time()
    consulta_db("Consulta 1")
    consulta_db("Consulta 2")
    consulta_db("Consulta 3")
    print("Tiempo:", round(time.time() - inicio, 2), "s")

def hilos():
    inicio = time.time()
    t1 = threading.Thread(target=consulta_db, args=("Consulta 1",))
    t2 = threading.Thread(target=consulta_db, args=("Consulta 2",))
    t3 = threading.Thread(target=consulta_db, args=("Consulta 3",))

    t1.start()
    t2.start()
    t3.start()

    t1.join()
    t2.join()
    t3.join()

    print("Tiempo:", round(time.time() - inicio, 2), "s")

async def consulta_async(nombre):
    tiempo = random.randint(1, 5)
    print(f"{nombre} inicia ({tiempo}s)")
    await asyncio.sleep(tiempo)
    print(f"{nombre} termina")

def async_op():
    async def main():
        inicio = time.time()
        await asyncio.gather(
            consulta_async("Consulta 1"),
            consulta_async("Consulta 2"),
            consulta_async("Consulta 3")
        )
        print("Tiempo:", round(time.time() - inicio, 2), "s")

    asyncio.run(main())

def procesos():
    inicio = time.time()
    p1 = multiprocessing.Process(target=consulta_db, args=("Consulta 1",))
    p2 = multiprocessing.Process(target=consulta_db, args=("Consulta 2",))
    p3 = multiprocessing.Process(target=consulta_db, args=("Consulta 3",))

    p1.start()
    p2.start()
    p3.start()

    p1.join()
    p2.join()
    p3.join()

    print("Tiempo:", round(time.time() - inicio, 2), "s")

# --------------------
# Gestor simple
# --------------------
while True:
    print("\nGESTOR")
    print("1. Secuencial")
    print("2. Hilos")
    print("3. Async")
    print("4. Procesos")
    print("5. Salir")

    op = input("Opción: ")

    if op == "1":
        secuencial()
    elif op == "2":
        hilos()
    elif op == "3":
        async_op()
    elif op == "4":
        procesos()
    elif op == "5":
        break
    else:
        print("Opción inválida")
