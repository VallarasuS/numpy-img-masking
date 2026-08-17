import numpy as np
import imageio.v3 as iio
import matplotlib.pyplot as plt

image = iio.imread(r"green.png")

image = image[::3,::3]

plt.imshow(image)
plt.show()