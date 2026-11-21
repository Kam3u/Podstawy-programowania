# Program rysuje wykres funkcji sinus dla kątów od 0 do 360 stopni.
import math
import matplotlib.pyplot as plt

x = list(range(0, 361))
y = [math.sin(math.radians(deg)) for deg in x]

plt.plot(x, y)
plt.show()
