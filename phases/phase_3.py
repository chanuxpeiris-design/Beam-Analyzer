import numpy as np
import matplotlib.pyplot as plt
from skimage import filters
from scipy.optimize import curve_fit

def generate_synthetic_beam(grid_size=500, center_x=250, center_y=250, sigma_x=30, sigma_y=30, noise_level=0.15):
    """Generates a synthetic noisy image."""
    x = np.linspace(0, grid_size - 1, grid_size)
    y = np.linspace(0, grid_size - 1, grid_size)
    X, Y = np.meshgrid(x, y)
    beam = np.exp(-(((X - center_x)**2) / (2 * sigma_x**2) + ((Y - center_y)**2) / (2 * sigma_y**2)))
    noise = np.random.normal(0, noise_level, (grid_size, grid_size))
    return np.clip(beam + noise, 0.0, 1.0)

def clean_beam_image(noisy_image):
    """Smooths the data using a Gaussian filter."""
    return filters.gaussian(noisy_image, sigma=3)

def gaussian_2d_model(M, amplitude, center_x, center_y, sigma_x, sigma_y, offset):
    """This is the mathematical template. We will force Scipy to adjust the 
    variables (center_x, center_y, etc.) until this template perfectly 
    matches our cleaned image."""
    X, Y = M # Unpacking the 2D grid of coordinates
    # Scipy requires 1D lists to do its math
    x = X.ravel() # Flattening the 2D grid of coordinates
    y = Y.ravel() # Flattening the 2D grid of coordinates
    
    # The 2D Gaussian formula
    g = offset + amplitude * np.exp(-(((x - center_x)**2) / (2 * sigma_x**2) + ((y - center_y)**2) / (2 * sigma_y**2)))
    return g #Here the offset defines the room noise while the amplitude defines the peak intensity of the beam

def analyze_beam(cleaned_image):
    """Extracts the exact beam parameters using curve fitting with physical bounds."""
    grid_size = cleaned_image.shape[0]
    x = np.linspace(0, grid_size - 1, grid_size)
    y = np.linspace(0, grid_size - 1, grid_size)
    X, Y = np.meshgrid(x, y)
    Z_data = cleaned_image.ravel()
    initial_guess = (1.0, grid_size/2, grid_size/2, 50.0, 50.0, 0.0)
    lower_bounds = [0.0, 0.0, 0.0, 0.0, 0.0, -1.0]
    upper_bounds = [5.0, grid_size, grid_size, 200.0, 200.0, 1.0]
    popt, pcov = curve_fit(
        gaussian_2d_model, 
        (X, Y), 
        Z_data, 
        p0=initial_guess, 
        bounds=(lower_bounds, upper_bounds)
    )
    
    return popt, X, Y

# Testing
if __name__ == "__main__":
    print("Generating beam...")
    raw_image = generate_synthetic_beam(center_x=280, center_y=150) # Intentionally off-center for testing purposes
    
    print("Filtering noise...")
    processed_image = clean_beam_image(raw_image)
    
    print("Running optimization algorithm...")
    optimal_params, X, Y = analyze_beam(processed_image)
    
    # Extract the numbers
    amp, cx, cy, sx, sy, offset = optimal_params
    
    print("-" * 30)
    print("DIAGNOSTIC RESULTS:")
    print(f"Calculated X Center: {cx:.2f} pixels")
    print(f"Calculated Y Center: {cy:.2f} pixels")
    print(f"Beam Spread (Sigma X): {sx:.2f} pixels")
    print(f"Beam Spread (Sigma Y): {sy:.2f} pixels")
    print("-" * 30)

    # Visualization
    plt.figure(figsize=(8, 8))
    plt.imshow(processed_image, cmap='viridis')
    
    # This draw a red crosshair at the exact mathematical center
    plt.axvline(x=cx, color='red', linestyle='--', label='Calculated X Center')
    plt.axhline(y=cy, color='red', linestyle='--', label='Calculated Y Center')
    
    plt.title("Automated Beam Diagnostic Analyzer")
    plt.legend()
    plt.show()