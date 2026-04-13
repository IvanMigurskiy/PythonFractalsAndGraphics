import pygame as pg
import numpy as np
import math


# Settings
res = width, height = 160, 100  # Window resolution
offset = np.array([1.3 * width, height]) // 2  # Offset for complex plane mapping
max_iter = 30  # Maximum iterations for fractal calculation
zoom = 2.2 / height  # Zoom factor

# Load texture image for coloring
texture = pg.image.load('img/texture.jpg')
texture_size = min(texture.get_size()) - 1  # Size of the texture's smallest dimension
texture_array = pg.surfarray.array3d(texture)  # Convert texture to array for pixel access


class Fractal:
    def __init__(self, app) -> None:
        self.app = app
        # Initialize a screen array with black color
        self.screen_array = np.full((width, height, 3), [0, 0, 0], dtype=np.uint8)

    def render(self):
        # Calculate fractal for each pixel
        for x in range(width):
            for y in range(height):
                # Map pixel to complex plane
                c = (x - offset[0]) * zoom + 1j * (y - offset[1]) * zoom
                z = 0
                num_iter = 0

                # Iterate Mandelbrot formula
                for i in range(max_iter):
                    z = z ** 2 + c
                    if abs(z) > 2:
                        break
                    num_iter += 1

                # Map number of iterations to texture color
                col = int(texture_size * num_iter / max_iter)
                self.screen_array[x, y] = texture_array[col, col]

    def update(self):
        # Update the fractal (currently just re-renders)
        self.render()

    def draw(self):
        # Draw the fractal on the Pygame window
        pg.surfarray.blit_array(self.app.screen, self.screen_array)

    def run(self):
        # Run one cycle: update and draw
        self.update()
        self.draw()


class App:
    def __init__(self) -> None:
        # Initialize Pygame window
        self.screen = pg.display.set_mode(res, pg.SCALED)
        self.clock = pg.time.Clock()
        # Instantiate fractal object
        self.fractal = Fractal(self)

    def run(self):
        # Main loop
        while True:
            self.screen.fill('black')  # Clear screen
            self.fractal.run()        # Calculate and draw fractal
            pg.display.flip()         # Update display

            # Handle events (exit on window close)
            [exit() for i in pg.event.get() if i.type == pg.QUIT]
            self.clock.tick()  # Cap the frame rate
            # Display FPS in window title
            pg.display.set_caption(f'FPS: {self.clock.get_fps():.2f}')


if __name__ == '__main__':
    app = App()
    app.run()
