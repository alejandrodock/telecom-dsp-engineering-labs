# Telecommunications, DSP & Control Systems Engineering Labs

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Languages: Python · MATLAB/Octave · JavaScript · C](https://img.shields.io/badge/Languages-Python%20%7C%20MATLAB%20%7C%20React%20%7C%20C-3776AB.svg)]()
[![Domain: Telecom · DSP · Control](https://img.shields.io/badge/Domain-Telecom%20%7C%20DSP%20%7C%20Control-008080.svg)]()

A curated, topic-organized collection of engineering laboratories, simulations, desktop GUIs, and web visualizers covering **Linear Control Systems**, **RF Transmission Lines**, **Stochastic Processes**, **Digital Signal Processing (DSP)**, **SDH Multiplexing**, **Information Theory (Huffman Coding)**, **Line Coding (HDB3)**, and **Mobile Network Planning & IoT ML APIs** *(developed during B.Sc. Electronic & Telecommunications Engineering studies at UMSA)*.

---

## Live Application & Signal Processing Captures

### IIR Digital Filter Design & Spectral Analysis (Python DSP Labs)
![DSP Filters and FFT Analysis](docs/screenshots/dsp-filters-and-fft.png)

### Interactive Huffman Coding Tree Visualizer (React + `vis-network`)

| Symbol Setup Screen | Generated Huffman Binary Tree & Entropy Metrics |
| :---: | :---: |
| ![Huffman Coding Setup](docs/screenshots/huffman-visualizer.png) | ![Huffman Tree Output](docs/screenshots/huffman-tree-result.png) |

---

## Module Overview

| # | Module | Stack | Highlights |
|---|---|---|---|
| **01** | [`01-linear-systems-and-control/`](01-linear-systems-and-control/) | MATLAB, Octave, C | Root Locus (`ldr01`), Bode plots, Routh–Hurwitz stability (`Routh.c`), oscilloscope step-response processing, and continuous/discrete PID controller simulations |
| **02** | [`02-transmission-lines-and-stochastic-processes/`](02-transmission-lines-and-stochastic-processes/) | Python, Jupyter | RF transmission line impedance/standing-wave calculations and interactive discrete random-variable PMF notebooks |
| **03** | [`03-digital-signal-processing/`](03-digital-signal-processing/) | Python, MATLAB, Simulink, Arduino | 12 Python DSP laboratories covering discrete-time convolution, Z-transform, IIR, Butterworth & Chebyshev filter design, spectral analysis, Simulink `.slx` models, and Arduino sampling |
| **04** | [`04-sdh-multiplexing-and-huffman-coding/`](04-sdh-multiplexing-and-huffman-coding/) | Python (PyQt), React, MATLAB | Interactive **PyQt SDH Multiplexer & Ring Capacity Simulator** (`sdh-mux-simulator-pyqt/`), MATLAB SDH scripts, and the interactive **React + Tailwind + `vis-network` Huffman Coding Visualizer** (`huffman-coding-visualizer-react/`) |
| **05** | [`05-line-coding-hdb3-and-erlang/`](05-line-coding-hdb3-and-erlang/) | Embedded C (PIC/MPLAB), MATLAB | 8-bit **HDB3** (High-Density Bipolar 3-Zero) line-code encoder firmware for PIC microcontrollers and companding / Erlang traffic script |
| **06** | [`06-mobile-networks-and-iot-ml-api/`](06-mobile-networks-and-iot-ml-api/) | Python (Tkinter, Flask, scikit-learn), MATLAB | **Cellular Mobile Frequency Planner** GUI (`mobile-frequency-planner/`) and a sanitized **Flask + `RandomForestRegressor` IoT Temperature Prediction REST API** (`iot-temperature-predictor-flask-ml/`, using env-only credentials) |

---

## Quick Start

```bash
# Interactive Huffman Coding Visualizer (React)
cd 04-sdh-multiplexing-and-huffman-coding/huffman-coding-visualizer-react
npm install && npm start

# PyQt SDH Multiplexer Simulator
python 04-sdh-multiplexing-and-huffman-coding/sdh-mux-simulator-pyqt/main.py

# Mobile Cellular Frequency Planner GUI
python 06-mobile-networks-and-iot-ml-api/mobile-frequency-planner/main.py
```

---

## Author & License

Developed by **Ivan Alejandro Mendoza Mendoza** (`iamendoza@ieee.org`). Licensed under the [MIT License](LICENSE).
