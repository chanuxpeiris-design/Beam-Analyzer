import numpy as np
import matplotlib.pyplot as plt
from skimage import filters
from scipy.optimize import curve_fit 

# Phase 1: Beam Generation
def generate_synthetic_beam(grid_size=500, center_x=250, center_y=250, sigma_x=30, sigma_y=30, noise_level=0.15):
    """To generates a synthetic noisy image for testing purposes."""
    x = np.linspace(0, grid_size - 1, grid_size)
    y = np.linspace(0, grid_size - 1, grid_size)
    X, Y = np.meshgrid(x, y)
    beam = np.exp(-(((X - center_x)**2) / (2 * sigma_x**2) + ((Y - center_y)**2) / (2 * sigma_y**2)))
    noise = np.random.normal(0, noise_level, (grid_size, grid_size))    
    return np.clip(beam + noise, 0.0, 1.0)

# Phase 2: Cleaning up the image
def clean_beam_image(noisy_image): 
    """Smooths the data using a Gaussian filter."""
    return filters.gaussian(noisy_image, sigma=3)

# Phase 3: The Math Engine

def gaussian_2d_model(M, amplitude, center_x, center_y, sigma_x, sigma_y, offset):
    """This is the mathematical template. We will force Scipy to adjust the 
    variables (center_x, center_y, etc.) until this template perfectly 
    matches our cleaned image."""
    X, Y = M 
    x = X.ravel()
    y = Y.ravel()
    
    g = offset + amplitude * np.exp(-(((x - center_x)**2) / (2 * sigma_x**2) + ((y - center_y)**2) / (2 * sigma_y**2)))
    return g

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
    print("Starting Beam Jitter Simulation (50 frames)...")
# Arrays to store the calculated centers over time
    x_history = []
    y_history = []
# The target center
    target_x = 250
    target_y = 250
# Simulate 50 consecutive beam shots
    for frame in range(50):
        actual_cx = np.random.normal(target_x, scale=5.0)
        actual_cy = np.random.normal(target_y, scale=5.0)
        
        raw_image = generate_synthetic_beam(center_x=actual_cx, center_y=actual_cy)
        processed_image = clean_beam_image(raw_image)
        
        optimal_params, _, _ = analyze_beam(processed_image)
        calc_cx = optimal_params[1]
        calc_cy = optimal_params[2]
        # Saving the calculated position to the lists
        x_history.append(calc_cx)
        y_history.append(calc_cy)
        
        if frame % 10 == 0:
            print(f"Processed frame {frame}/50...")

    # Data Analysis
    jitter_x = np.std(x_history)
    jitter_y = np.std(y_history)

    print("-" * 30)
    print("JITTER ANALYSIS COMPLETE")
    print(f"X-Axis Jitter (Std Dev): {jitter_x:.2f} pixels")
    print(f"Y-Axis Jitter (Std Dev): {jitter_y:.2f} pixels")
    print("-" * 30)

    # Visualization
    plt.figure(figsize=(8, 8))
    plt.title("Beam Position Stability over 50 Pulses")
    
    # Plotting all the calculated centers as red dots
    plt.scatter(x_history, y_history, color='red', alpha=0.6, label='Calculated Beam Centers')
    
    # Drawing the target crosshairs
    plt.axvline(x=target_x, color='black', linestyle='--', label='Target Center (X)')
    plt.axhline(y=target_y, color='black', linestyle='--', label='Target Center (Y)')
    
    plt.xlabel("X Pixel Position")
    plt.ylabel("Y Pixel Position")
    plt.legend()
    plt.grid(True)
    plt.show()