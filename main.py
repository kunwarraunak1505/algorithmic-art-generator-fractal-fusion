import numpy as np
import matplotlib.pyplot as plt
import random

def generate_fractal(iterations, color_palette):
    """Generates a fractal image using a recursive algorithm."""

    width, height = 512, 512
    image = np.zeros((height, width, 3), dtype=np.uint8)

    def mandelbrot(c, max_iter):
        z = c
        n = 0
        while abs(z) <= 2 and n < max_iter:
            z = z*z + c
            n += 1
        return n

    for x in range(width):
        for y in range(height):
            c = complex(-2 + x * 3 / width, -1.5 + y * 3 / height)
            m = mandelbrot(c, iterations)
            if m < iterations:
                color_index = int(m * len(color_palette) / iterations)
                image[y, x] = color_palette[color_index]

    return image

def create_color_palette(num_colors):
    """Creates a random color palette."""
    palette = []
    for _ in range(num_colors):
        r = random.randint(0, 255)
        g = random.randint(0, 255)
        b = random.randint(0, 255)
        palette.append([r, g, b])
    return palette

# Generate a color palette with 64 colors
color_palette = create_color_palette(64)

# Generate the fractal image with 100 iterations
fractal_image = generate_fractal(100, color_palette)

# Display the image
plt.imshow(fractal_image)
plt.axis('off')
plt.show()

#Save the image (optional)
#plt.imsave("fractal_art.png", fractal_image)