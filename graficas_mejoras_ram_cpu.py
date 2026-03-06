import matplotlib.pyplot as plt
from simulacion import ejecutar_simulacion


def graficar_mejoras_ram_cpu():

    procesos = [25, 50, 100, 150, 200]

    # Mejora 1: RAM 200
    promedios_ram = []
    for n in procesos:
        promedio, _ = ejecutar_simulacion(
            total=n,
            intervalo=10,
            ram_cap=200,
            cpu_speed=3,
            cpu_count=1
        )
        promedios_ram.append(promedio)

    # Mejora 2: CPU más rápido
    promedios_cpu = []
    for n in procesos:
        promedio, _ = ejecutar_simulacion(
            total=n,
            intervalo=10,
            ram_cap=100,
            cpu_speed=6,
            cpu_count=1
        )
        promedios_cpu.append(promedio)

    plt.plot(procesos, promedios_ram, marker='o', label="RAM = 200")
    plt.plot(procesos, promedios_cpu, marker='s', label="CPU = 6 instrucciones")

    plt.xlabel("Número de procesos")
    plt.ylabel("Tiempo promedio en el sistema")
    plt.title("Mejoras: RAM vs CPU más rápido")
    plt.legend()
    plt.grid(True)

    plt.savefig("grafica_ram_vs_cpu.png")
    plt.show()


if __name__ == "__main__":
    graficar_mejoras_ram_cpu()