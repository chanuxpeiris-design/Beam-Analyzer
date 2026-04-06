import numpy as np
import matplotlib.pyplot as plt

def generate_synthetic_beam(grid_size=500, center_x=250, center_y=250, sigma_x=30, sigma_y=30, noise_level=0.15):
    """Generates a synthetic noisy image of an electron beam."""
    x = np.linspace(0, grid_size - 1, grid_size) # Creating the grid of x-coordinates
    y = np.linspace(0, grid_size - 1, grid_size) # Creating the grid of y-coordinates
    X, Y = np.meshgrid(x, y) # Creating the 2D grid of coordinates
    beam = np.exp(-(((X - center_x)**2) / (2 * sigma_x**2) + ((Y - center_y)**2) / (2 * sigma_y**2))) # Creating a 2D Gaussian beam pattern
    noise = np.random.normal(0, noise_level, (grid_size, grid_size)) # Adding noise to the beam pattern
    noisy_beam = beam + noise # Adding the noise to the beam pattern
    final_image = np.clip(noisy_beam, 0.0, 1.0) # Clipping the beam pattern to be between 0 and 1
    
    return final_image

# Testing
if __name__ == "__main__":
    simulated_image = generate_synthetic_beam()
    plt.imshow(simulated_image, cmap='viridis') # 'viridis' is a color map used heavily in physical science
    plt.colorbar(label='Pixel Intensity')
    plt.title("Raw Noisy Electron Beam on YAG Screen")
    plt.show()