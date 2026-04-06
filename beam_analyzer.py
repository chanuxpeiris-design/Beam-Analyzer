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
    print("Initializing ARES Live Telemetry Dashboard...")

    # Turning on Matplotlib's Interactive Mode
    plt.ion()
    
    # Setting up the Dashboard Layout (1 Row, 3 Columns)
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(16, 5))
    fig.canvas.manager.set_window_title('DESY ARES - Live Beam Diagnostics')

    # Data buckets
    x_history, y_history = [], []
    sx_history, sy_history = [], []
    frames = []

    # The ideal starting state
    target_x, target_y = 250.0, 250.0
    base_sigma_x, base_sigma_y = 30.0, 30.0

    # The live loop (Simulating 100 camera frames)
    for frame in range(100):
        # Simulating hardware behavior
        # Jitter: The beam randomly vibrates around the center
        actual_cx = np.random.normal(target_x, scale=3.0)
        actual_cy = np.random.normal(target_y, scale=3.0)
        
        # Hardware Failure Simulation: 
        # The X-axis magnet is slowly losing power, so the beam gets wider over time!
        drift_sigma_x = base_sigma_x + (frame * 0.5) 
        
        # Acquiring and processing data
        raw_image = generate_synthetic_beam(
            center_x=actual_cx, center_y=actual_cy, 
            sigma_x=drift_sigma_x, sigma_y=base_sigma_y
        )
        processed_image = clean_beam_image(raw_image)
        
        # Running the math engine
        optimal_params, _, _ = analyze_beam(processed_image)
        amp, cx, cy, sx, sy, offset = optimal_params
        
        # Storing the data
        frames.append(frame)
        x_history.append(cx)
        y_history.append(cy)
        sx_history.append(sx)
        sy_history.append(sy)

        # Updating the dashboard visuals
        # Clear the old data from the screens
        ax1.cla()
        ax2.cla()
        ax3.cla()

        # Screen 1: Live Camera Feed
        ax1.imshow(processed_image, cmap='viridis')
        ax1.axvline(x=cx, color='red', linestyle='--')
        ax1.axhline(y=cy, color='red', linestyle='--')
        ax1.set_title(f"Live Camera Feed\nAmplitude: {amp:.2f}")

        # Screen 2: Position Jitter Map
        ax2.scatter(x_history, y_history, color='red', alpha=0.5)
        ax2.axvline(x=target_x, color='black', linestyle=':')
        ax2.axhline(y=target_y, color='black', linestyle=':')
        # Locking the axes so we can actually see the movement relative to the screen size
        ax2.set_xlim(200, 300) 
        ax2.set_ylim(200, 300)
        ax2.set_title("Beam Position Jitter")
        ax2.set_xlabel("X Position")
        ax2.set_ylabel("Y Position")

        # Screen 3: Beam Shape Evolution (Sigma tracking)
        ax3.plot(frames, sx_history, color='orange', label='Sigma X (Width)', linewidth=2)
        ax3.plot(frames, sy_history, color='blue', label='Sigma Y (Height)', linewidth=2)
        ax3.set_xlim(0, 100)
        ax3.set_ylim(20, 100)
        ax3.set_title("Beam Shape Defocusing Alert")
        ax3.set_xlabel("Time (Frames)")
        ax3.set_ylabel("Spread (Pixels)")
        ax3.legend()

        # Forcing the UI to refresh and pausing for 50 milliseconds
        plt.tight_layout()
        plt.pause(0.05)

    # When the loop finishes, turning off the interactive mode so the window doesn't stay open after the program finishes
    plt.ioff()
    print("Diagnostic run complete.")
    plt.show()