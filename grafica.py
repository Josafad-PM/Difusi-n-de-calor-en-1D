import numpy as np
import matplotlib.pyplot as plt

# Datos
t = np.linspace(0, 10, 100)
y = 2 * np.cos(2 * t)

# Gráfica
plt.plot(t, y)
plt.title("Gráfica de la solución y(t) = 2cos(2t)")
plt.xlabel("Tiempo")
plt.ylabel("y(t)")

# Nombre del autor
plt.text(5, -2.5, "Autor: Palacios Martinez Josafad", ha='center')

plt.grid(True)
plt.show()