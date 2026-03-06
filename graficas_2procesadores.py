import matplotlib.pyplot as plt
from simulacion import ejecutar_simulacion


def graficar_dos_procesadores():

    procesos = [25, 50, 100, 150, 200]

    # 1 CPU
    promedios_1cpu = []
    for n in procesos:
        promedio, _ = ejecutar_simulacion(
            total=n,
            intervalo=10,
            ram_cap=100,
            cpu_speed=3,
            cpu_count=1
        )
        promedios_1cpu.append(promedio)

    # 2 CPUs
    promedios_2cpu = []
    for n in procesos:
        promedio, _ = ejecutar_simulacion(
            total=n,
            intervalo=10,
            ram_cap=100,
            cpu_speed=3,
            cpu_count=2
        )
        promedios_2cpu.append(promedio)

    plt.plot(procesos, promedios_1cpu, marker='o', label="1 CPU")
    plt.plot(procesos, promedios_2cpu, marker='s', label="2 CPUs")

    plt.xlabel("Número de procesos")
    plt.ylabel("Tiempo promedio en el sistema")
    plt.title("Comparación: 1 CPU vs 2 CPUs")
    plt.legend()
    plt.grid(True)

    plt.savefig("grafica_1cpu_vs_2cpu.png")
    plt.show()


if __name__ == "__main__":
    graficar_dos_procesadores()