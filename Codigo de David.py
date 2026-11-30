import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]

y = [10, 15, 13, 18, 22, 25, 20, 28, 30, 27, 35, 32, 38, 40, 37, 45, 43, 48, 50, 55]

plt.plot(x, y, color="red", marker="o", linestyle="--", linewidth=2)

plt.title("Gráfica lineal de ejemplo")
plt.xlabel("Eje X")
plt.ylabel("Eje Y")

plt.grid(True)

plt.show()