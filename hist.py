import matplotlib.pyplot as plt
import numpy as np


data = np.random.normal(0, 1, 100)
plt.hist(data, bins=10,color='darkturquoise',edgecolor='darkslategrey')
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Histogram')
plt.show()