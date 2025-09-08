import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
#import requestsIlagan

print("✅ Libraries imported successfully!")

# Quick NumPy test
arr = np.array([1, 2, 3, 4, 5])
print("Array mean:", arr.mean())

# Quick Pandas test
df = pd.DataFrame({"hours": [1, 2, 3], "scores": [50, 60, 70]})
print("DataFrame:\n", df)

# Quick plot
df.plot(x="hours", y="scores", kind="line")
plt.show()
