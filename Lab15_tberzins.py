import matplotlib.pyplot as plt
import numpy as np
"""Math Plot Program
Tali Berzins
To make a plot of function using matplotlib
05/03/2026"""


x = [1,2,3,5]
y = [5,10,15,20]
#Generate 500 angle angle values from 0 ro 4pi
theta = np.linspace(0, 4 *np.pi, 500)
#Radius increases with theta, 0.5 is determining how spread out the spiral is
r = 0.5 * theta

#Converts radius and theta to standard x and y coordinates
x= r*np.cos(theta)
y= r*np.sin(theta)
plt.figure(figsize=(6, 6))
plt.plot(x, y, label='Spiral', color='green', marker='o')

plt.title("Spiral Graph")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend() # Shows the label 'Growth'
plt.grid(True) # Adds a background grid


# Save plot as PNG image
plt.savefig("spiral_plot.png", dpi=300, bbox_inches="tight")

# Show plot
plt.show()