import matplotlib.pyplot as plt
import numpy as np

data=[np.random.normal(0, std, 100) for std in range(1, 4)]
plt.boxplot(data)
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Box Plot')
plt.show()