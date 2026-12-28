import numpy as np
import matplotlib.pyplot as plt

# Define the complex numbers from the table
real_parts = np.array([0.6, 0.5196148749, 0.2999987276, -0.3000025449, -0.6, -0.2999949102])
imag_parts = np.array([0, -0.3000006362, -0.5196159769, -0.519613773, 0.000004407846124, 0.5196181808])
complex_numbers = real_parts + 1j * imag_parts

# Calculate phase angles in degrees and magnitudes
phase_angles = np.angle(complex_numbers, deg=True)
magnitudes = np.abs(complex_numbers)

# Create a single figure
plt.figure(figsize=(10, 10))
ax = plt.gca()

# Plot vectors and points
for i, z in enumerate(complex_numbers):
    # Plot the vector
    ax.quiver(0, 0, z.real, z.imag, angles='xy', scale_units='xy', scale=1, color=f'C{i}', alpha=0.7)
    # Plot the point at the end of the vector
    plt.plot(z.real, z.imag, 'o', color=f'C{i}', 
             label=f'Punto {i+1}: {z:.3f}, φ={phase_angles[i]:.2f}°, |z|={magnitudes[i]:.4f}')
    # Add phase angle text near the point
    plt.text(z.real * 1.1, z.imag * 1.1, f'{phase_angles[i]:.2f}°', 
             color=f'C{i}', fontsize=10, ha='center', va='center')

# Generate points for a circular trace
theta = np.linspace(0, 2*np.pi, 100)  # 100 points for smooth circle
radius = 0.6  # Use the approximate magnitude of the points
circle_x = radius * np.cos(theta)
circle_y = radius * np.sin(theta)

# Plot the circular trace
plt.plot(circle_x, circle_y, 'k--', alpha=0.5, linewidth=1, label='Traza Circular')

# Add grid and center lines
plt.grid(True)
plt.axhline(y=0, color='k', linestyle='-', alpha=0.3)
plt.axvline(x=0, color='k', linestyle='-', alpha=0.3)

# Set labels and title
plt.xlabel('Real')
plt.ylabel('Imag')
plt.title('Lugar de las Raíces SIN PÉRDIDA', fontsize=16)

# Set equal aspect ratio and limits
plt.axis('equal')
plt.xlim(-0.7, 0.7)
plt.ylim(-0.7, 0.7)

# Add legend
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')

# Adjust layout
plt.tight_layout()

# Show the plot
plt.show()

# Print phase angles and magnitudes
print("\nPhase angles (degrees) and magnitudes with respect to the real axis:")
for i, (angle, mag) in enumerate(zip(phase_angles, magnitudes)):
    print(f"Punto {i+1}: φ={angle:.2f}°, |z|={mag:.4f}")
'''
import numpy as np
import matplotlib.pyplot as plt

# Define the complex numbers from the table
real_parts = np.array([0.6, 0.5196148749, 0.2999987276, -0.3000025449, -0.6, -0.2999949102])
imag_parts = np.array([0, -0.3000006362, -0.5196159769, -0.519613773, 0.000004407846124, 0.5196181808])
complex_numbers = real_parts + 1j * imag_parts

# Calculate phase angles in degrees
phase_angles = np.angle(complex_numbers, deg=True)

# Create the plot
plt.figure(figsize=(10, 10))
ax = plt.gca()

# Plot each vector
for i, z in enumerate(complex_numbers):
    plt.quiver(0, 0, z.real, z.imag, angles='xy', scale_units='xy', scale=1, 
              label=f'Vector {i+1}: {z:.3f}, φ={phase_angles[i]:.2f}°')

# Set plot parameters
plt.grid(True)
plt.axhline(y=0, color='k', linestyle='-', alpha=0.3)
plt.axvline(x=0, color='k', linestyle='-', alpha=0.3)
plt.xlabel('Real Axis')
plt.ylabel('Imaginary Axis')
plt.title('Complex Vectors in the Complex Plane')

# Set equal aspect ratio and reasonable limits
plt.axis('equal')
plt.xlim(-1, 1)
plt.ylim(-1, 1)

# Add legend
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')

# Adjust layout to prevent legend overlap
plt.tight_layout()

# Show the plot
plt.show()

# Print phase angles
print("\nPhase angles (degrees) with respect to the real axis:")
for i, angle in enumerate(phase_angles):
    print(f"Vector {i+1}: {angle:.2f}°")

'''