import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d

# Define the complex numbers from the table
real_parts = np.array([0.6, 0.5004901469, 0.2783218654, -0.2582145833, -0.4791097312, -0.2222416956])
imag_parts = np.array([0, -0.2889589381, -0.482070338, -0.4472357191, 0.00000351973662, 0.3849426161])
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

# Prepare for smooth interpolation (spiral trace)
# Append the first point to close the loop smoothly
real_parts_closed = np.append(real_parts, real_parts[0])
imag_parts_closed = np.append(imag_parts, imag_parts[0])
t = np.linspace(0, 1, len(real_parts_closed))  # Parameter for interpolation
t_fine = np.linspace(0, 1, 100)  # Finer parameter for smooth curve

# Interpolate real and imaginary parts separately
interp_real = interp1d(t, real_parts_closed, kind='cubic')
interp_imag = interp1d(t, imag_parts_closed, kind='cubic')

# Generate smooth spiral points
smooth_real = interp_real(t_fine)
smooth_imag = interp_imag(t_fine)

# Plot the smooth spiral trace
plt.plot(smooth_real, smooth_imag, 'k--', alpha=0.5, linewidth=1, label='Traza Espiral')

# Add grid and center lines
plt.grid(True)
plt.axhline(y=0, color='k', linestyle='-', alpha=0.3)
plt.axvline(x=0, color='k', linestyle='-', alpha=0.3)

# Set labels and title
plt.xlabel('Real')
plt.ylabel('Imag')
plt.title('Lugar de las Raíces CON PÉRDIDA', fontsize=16)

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