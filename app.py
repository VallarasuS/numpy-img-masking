# imageio
# matplotlib

# py -m pip install imageio
# py -m pip install matplotlib

import numpy as np
import imageio.v3 as iio
import matplotlib.pyplot as plt

# Height x Width x RGB
image = iio.imread(r"green.png")

# Boolean mask for green pixels
# R value greater than 150 also greater than G & B
green = (image[:,:,1] > 150) & (image[:,:,1] > image[:,:,0]) & (image[:,:,1] > image[:,:,2])

# Clone and add alpha channel for transparency
# alpha = np.full(image.shape[:2], 255, dtype=np.uint8)
# image = np.dstack((image, alpha))
image[green] = 255 # 0 -> transparent

iio.imwrite("out.png", image)

plt.imshow(image)
plt.show()