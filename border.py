import numpy as np
import imageio.v3 as iio
import matplotlib.pyplot as plt

image = iio.imread(r"green.png")

(w, h, c) = image.shape
border = np.full((w + 40, h + 40, c),  [0,0,0])
border[20:-20, 20:-20] = image

plt.imshow(border)
plt.show()