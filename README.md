# Automated Beam Diagnostics and Stability Monitoring using Gaussian Fitting

## Overview
This project presents a simplified simulation and analysis pipeline for electron beam diagnostics, inspired by the stability challenges in real-world accelerator environments. The system generates synthetic beam images, processes noisy data, extracts physical beam parameters using mathematical modeling, and monitors beam stability over time through a live visualization dashboard. 

The core objective is to replicate how accelerator facilities measure beam properties such as position, size, and stability using imaging systems. This aligns strongly with mechanical engineering and accelerator physics, as beam quality is directly influenced by mechanical alignment, thermal effects, and hardware performance. The project demonstrates how computational tools can be used to interpret physical phenomena and detect system-level issues such as vibration (jitter) and hardware degradation (beam spreading).

## Fundamental Concepts

### 1. Electron Beam Profile and Gaussian Distribution
In particle accelerators, electron beams consist of many particles with slight variations in position and velocity. Due to statistical effects, the spatial distribution of these particles follows a Gaussian (normal) distribution. The beam intensity is modeled as:

$$I(x, y) = A \cdot \exp\left(-\left(\frac{(x-x_0)^2}{2\sigma_x^2} + \frac{(y-y_0)^2}{2\sigma_y^2}\right)\right)$$

Where:
* **$(x_0, y_0)$**: Beam centroid (position)
* **$(\sigma_x, \sigma_y)$**: Beam spread (standard deviation)
* **$A$**: Peak intensity

This distribution forms the basis for beam diagnostics, as it allows extraction of meaningful physical parameters from image data.

### 2. Beam Diagnostics Using Imaging
In real systems, the beam is directed onto a scintillator screen (e.g., YAG crystal), which emits light upon electron impact. A camera captures this light as an image representing the beam profile. We need to extract:
* Beam position (centroid)
* Beam size (spread)
* Beam shape (symmetry or distortion)
* Temporal stability

### 3. Noise and Signal Processing
Real beam images contain noise due to camera electronics, background radiation, and environmental disturbances. To solve this, a Gaussian filter is applied to smooth the image and reduce high-frequency noise while preserving the beam structure.

### 4. Curve Fitting and Parameter Extraction
The core mathematical step involves fitting a Gaussian model to the processed image using nonlinear optimization. The algorithm minimizes the error between observed image data and the Gaussian model. This is achieved using least squares optimization:

$$\text{Error} = \sum (\text{Observed} - \text{Model})^2$$

The output provides:
* Beam center $(x_0, y_0)$
* Beam spread $(\sigma_x, \sigma_y)$
* Intensity and background offset

This process is an example of solving an inverse problem, where system parameters are inferred from measured data.

### 5. Beam Stability and Jitter
Jitter refers to random fluctuations in beam position over time. It is quantified using standard deviation. Low jitter indicates a stable system, while high jitter suggests mechanical or electromagnetic instability.

$$\sigma = \sqrt{\frac{1}{N} \sum (x_i - \mu)^2}$$

### 6. Beam Drift and Defocusing
Unlike jitter (random), drift represents systematic changes over time. In this project, beam spreading (increase in $\sigma$) simulates hardware degradation such as magnet weakening, misalignment, or thermal expansion effects. Monitoring this trend is critical for early fault detection.

## System Implementation

1. **Synthetic beam generation**: A 2D Gaussian beam is generated using NumPy. Random noise is added to simulate real-world measurement imperfections. This allows controlled testing without requiring real experimental data.
2. **Image cleaning**: A Gaussian filter (from scikit-image) is applied to remove noise and enhance the signal. This step improves the accuracy of parameter extraction.
3. **Mathematical modeling**: A Gaussian model is defined and fitted to the cleaned image using SciPy's curve fitting tools. The model parameters are adjusted iteratively to best match the observed data.
4. **Real-time monitoring dashboard**: Using Matplotlib in interactive mode, three key visualizations are generated:
   * Live beam image with detected center
   * Beam position jitter map (scatter plot over time)
   * Beam shape evolution ($\sigma_x$ and $\sigma_y$ trends)

## Justification of Technical Choices

1. **NumPy** is used because of its efficient numerical computations, ideal for matrix-based image representation, and used for Gaussian generation and noise simulation.
2. **Matplotlib** is used as a standard scientific plotting library and supports real-time visualization via interactive mode. It also enables creation of diagnostic dashboards.
3. **Scikit-Image** is specialized for image processing, and its Gaussian filtering is computationally efficient and widely used in signal smoothing.
4. **SciPy (curve_fit)** is a robust optimization engine that performs nonlinear least squares fitting, essential for extracting physical parameters from noisy data.
5. **Gaussian Model** was chosen because it is a physically accurate representation of beam distribution and widely used in accelerator physics. It also enables direct interpretation of beam properties.

## Engineering Relevance

This project bridges mechanical engineering and accelerator physics by demonstrating how physical system behavior is monitored and analyzed computationally. Key connections include:
* Mechanical vibrations $\rightarrow$ beam jitter
* Thermal expansion $\rightarrow$ beam drift
* Alignment errors $\rightarrow$ beam displacement
* Magnet performance $\rightarrow$ beam focusing

## Applications in Real Systems

This type of analysis is used for:
* Beam alignment and calibration
* Accelerator tuning
* Fault detection and predictive maintenance
* Ensuring experimental precision

## Conclusion
This project demonstrates a complete pipeline for beam diagnostics, from simulation to parameter extraction and stability monitoring. It highlights the importance of combining physics-based modeling with computational tools to analyze complex systems. The approach reflects real-world practices in accelerator facilities and provides a strong foundation for further exploration in beam diagnostics, system optimization, and interdisciplinary engineering applications.
