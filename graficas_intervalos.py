import matplotlib.pyplot as plt
from simulacion import ejecutar_simulacion


def graficar_intervalos():

    procesos = [25, 50, 100, 150, 200]
    intervalos = [10, 5, 1]

    for intervalo in intervalos:

        promedios = []

        for n in procesos:
            promedio, _ = ejecutar_simulacion(
                total=n,
                intervalo=intervalo,
                ram_cap=100,
                cpu_speed=3,
                cpu_count=1
            )
            promedios.append(promedio)

        plt.plot(procesos, promedios, marker='o', label=f"Intervalo {intervalo}")

    plt.xlabel("Número de procesos")
    plt.ylabel("Tiempo promedio en el sistema")
    plt.title("Comparación de Intervalos (RAM=100, CPU=1)")
    plt.legend()
    plt.grid(True)

    plt.savefig("grafica_intervalos.png")
    plt.show()


if __name__ == "__main__":
    graficar_intervalos()