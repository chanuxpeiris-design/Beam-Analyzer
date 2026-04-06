import numpy as np
import matplotlib.pyplot as plt
from skimage import filters 

def generate_synthetic_beam(grid_size=500, center_x=250, center_y=250, sigma_x=30, sigma_y=30, noise_level=0.15):
    """Generates a synthetic noisy image of an electron beam."""
    x = np.linspace(0, grid_size - 1, grid_size)
    y = np.linspace(0, grid_size - 1, grid_size)
    X, Y = np.meshgrid(x, y)
    beam = np.exp(-(((X - center_x)**2) / (2 * sigma_x**2) + ((Y - center_y)**2) / (2 * sigma_y**2)))
    noise = np.random.normal(0, noise_level, (grid_size, grid_size))
    noisy_beam = beam + noise
    return np.clip(noisy_beam, 0.0, 1.0)

def clean_beam_image(noisy_image):
    """Takes a noisy image and applies a Gaussian filter to smooth the data."""
    cleaned_image = filters.gaussian(noisy_image, sigma=3) # Applying a Gaussian filter to smooth the data
    return cleaned_image

# Testing
if __name__ == "__main__":
    raw_image = generate_synthetic_beam()
    processed_image = clean_beam_image(raw_image) 
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5)) # Creates a window with 2 panels
    ax1.imshow(raw_image, cmap='viridis')
    ax1.set_title("Raw Noisy Camera Feed")
    ax2.imshow(processed_image, cmap='viridis')
    ax2.set_title("Processed Signal")
    plt.show()