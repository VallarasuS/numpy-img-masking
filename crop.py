import numpy as np
import imageio.v3 as iio
import matplotlib.pyplot as plt

image = iio.imread(r"green.png")
image = image[0:600,350:950,:]

plt.imshow(border)
plt.show()