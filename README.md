# Linux Equalizer (SteelSeries GG Sonar Clone)

A lightweight graphical 10-band parametric equalizer for Linux, inspired by SteelSeries GG Sonar.

## Features
- 10-band parametric EQ (31Hz, 62Hz, 125Hz, 250Hz, 500Hz, 1kHz, 2kHz, 4kHz, 8kHz, 16kHz)
- Adjust gain from -12dB to +12dB
- Dark-themed UI mimicking the look and feel of modern gaming software
- Built with Python and `tkinter`

## Requirements
- Python 3.x
- `tkinter` (Usually included with Python, but on some Linux distributions you may need to install `python3-tk`)

## Installation & Running
Clone this repository and run the equalizer script directly.

```bash
# Ensure tkinter is installed (Ubuntu/Debian example)
sudo apt-get install python3-tk

# Run the app
python3 equalizer.py
```

## Future Work
- Connect the frontend GUI sliders to actual audio backends (e.g., PulseAudio, PipeWire via tools like `EasyEffects` or raw `pulsectl`).
- Add routing capabilities for different virtual audio streams.
- Implement save/load functionality for EQ presets.
