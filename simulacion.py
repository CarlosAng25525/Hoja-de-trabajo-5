import simpy
import random
import statistics

RANDOM_SEED = 42

def proceso(env, name, cpu, ram, tiempos, cpu_speed):

    llegada = env.now

    memoria = random.randint(1, 10)
    yield ram.get(memoria)

    instrucciones = random.randint(1, 10)

    while instrucciones > 0:

        with cpu.request() as req:
            yield req

            ejecutar = min(cpu_speed, instrucciones)
            yield env.timeout(1)
            instrucciones -= ejecutar

        if instrucciones <= 0:
            break

        evento = random.randint(1, 21)

        if evento == 1:
            yield env.timeout(1)

    yield ram.put(memoria)

    salida = env.now
    tiempos.append(salida - llegada)


def generador(env, total, intervalo, cpu, ram, tiempos, cpu_speed):

    for i in range(total):
        yield env.timeout(random.expovariate(1.0 / intervalo))
        env.process(proceso(env, f"P{i}", cpu, ram, tiempos, cpu_speed))


def ejecutar_simulacion(total, intervalo, ram_cap, cpu_speed, cpu_count):

    random.seed(RANDOM_SEED)

    env = simpy.Environment()
    cpu = simpy.Resource(env, capacity=cpu_count)
    ram = simpy.Container(env, init=ram_cap, capacity=ram_cap)

    tiempos = []

    env.process(generador(env, total, intervalo, cpu, ram, tiempos, cpu_speed))
    env.run()

    promedio = statistics.mean(tiempos)
    desviacion = statistics.stdev(tiempos)

    return promedio, desviacion
if __name__ == "__main__":

    promedio, desviacion = ejecutar_simulacion(
        total=25,
        intervalo=10,
        ram_cap=100,
        cpu_speed=3,
        cpu_count=1
    )

    print("Promedio:", promedio)
    print("Desviación:", desviacion)