import numpy as np
import matplotlib.pyplot as plt
import tkinter as tk

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.initialize()

    def initialize(self):
        # Variable for parameter 'a', controlled by the slider
        self.a = tk.DoubleVar()
        self.a.set(1.0)  # Initial value of 'a'

        # Create a slider to change the value of 'a'
        slider_a = tk.Scale(self, from_=10, to=1, resolution=0.1,
                            label='a', variable=self.a,
                            command=self.on_change)
        slider_a.pack(side=tk.LEFT, padx=0, fill=None, expand=False)

        # Set up a polar plot
        plt.subplot(polar=True)

        # Generate an array of angles from 0 to 2*pi with a very small step
        self.phi = np.arange(0, 2 * np.pi, 0.0001)

        # Filter angles where cos(2*phi) >= 0
        self.phi2 = self.phi[np.cos(2 * self.phi) >= 0]

        # Calculate the radius based on current 'a' value
        self.rho = np.sqrt(np.power(self.a.get(), 2) * np.cos(2 * self.phi2))

        # Plot the initial graph
        self.plot_line, = plt.plot(self.phi2, self.rho, lw=2)
        plt.show()

    def on_change(self, value):
        # Update the graph when the slider value changes
        plt.clf()  # Clear current figure
        plt.subplot(polar=True)

        # Recalculate the radius based on the new 'a' value
        self.rho = np.sqrt(np.power(self.a.get(), 2) * np.cos(2 * self.phi2))

        # Redraw the plot with the updated data
        self.plot_line, = plt.plot(self.phi2, self.rho, lw=2)
        plt.draw()

if __name__ == '__main__':
    app = App()
    app.mainloop()
