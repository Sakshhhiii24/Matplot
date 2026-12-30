import matplotlib.pyplot as plt
import numpy as np

x=np.random.rand(25)
y=np.random.rand(25)
plt.scatter(x, y, color='orange', edgecolors='black')
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Scatter Plot')
plt.show()