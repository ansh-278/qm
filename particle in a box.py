import numpy as np
import matplotlib.pyplot as plt
l =10   # length of inpenetrable barrier/walls
n = int(input("Enter the principle quantum number: "))      # get principle quantum number
x=np.linspace(0, l, 100)
psi = np.sqrt(2/l)*np.sin(n*np.pi*x/l)
probability_density = psi**2
plt.plot(x,probability_density,label='Probability Density')
plt.plot(x, psi, label='Wavefunction')
plt.title(f'Probability Density for n={n}')
plt.xlabel('Position')
plt.ylabel('Probability Density')
plt.legend()
plt.grid(True)
plt.show()
