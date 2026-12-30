import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

data=np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
sns.heatmap(data, annot=True, cmap='rocket',linecolor='white', linewidths=0.5)
plt.title('Heatmap')
plt.show()