import tkinter as tk
from tkinter import ttk

class EqualizerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Linux Equalizer (SteelSeries GG Sonar Clone)")
        self.root.geometry("800x400")

        # Configure a dark theme appearance
        self.root.configure(bg="#1e1e1e")
        style = ttk.Style()
        style.theme_use('default')
        style.configure('TFrame', background='#1e1e1e')
        style.configure('TLabel', background='#1e1e1e', foreground='#ffffff')
        style.configure('Horizontal.TScale', background='#1e1e1e')

        self.main_frame = ttk.Frame(self.root, padding="20")
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        self.title_label = ttk.Label(self.main_frame, text="Parametric Equalizer", font=('Helvetica', 16, 'bold'))
        self.title_label.pack(pady=(0, 20))

        self.sliders_frame = ttk.Frame(self.main_frame)
        self.sliders_frame.pack(fill=tk.BOTH, expand=True)

        # Standard 10-band equalizer frequencies
        self.frequencies = ["31Hz", "62Hz", "125Hz", "250Hz", "500Hz", "1kHz", "2kHz", "4kHz", "8kHz", "16kHz"]
        self.sliders = []

        for i, freq in enumerate(self.frequencies):
            frame = ttk.Frame(self.sliders_frame)
            frame.grid(row=0, column=i, padx=10, sticky="ns")

            # Gain label (top)
            gain_var = tk.StringVar(value="0.0")
            gain_label = ttk.Label(frame, textvariable=gain_var, font=('Helvetica', 10))
            gain_label.pack(pady=(0, 5))

            # Slider
            slider = ttk.Scale(
                frame,
                from_=12.0,
                to=-12.0,
                orient=tk.VERTICAL,
                length=200,
                command=lambda val, var=gain_var: var.set(f"{float(val):.1f}")
            )
            slider.set(0)
            slider.pack(expand=True, fill=tk.Y)

            # Frequency label (bottom)
            freq_label = ttk.Label(frame, text=freq, font=('Helvetica', 10))
            freq_label.pack(pady=(5, 0))

            self.sliders.append(slider)

            # Configure grid weights to space evenly
            self.sliders_frame.grid_columnconfigure(i, weight=1)

if __name__ == "__main__":
    root = tk.Tk()
    app = EqualizerApp(root)
    root.mainloop()
