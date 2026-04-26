import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

data = np.array([10,20,30])

df = pd.DataFrame(data, columns=["Values"])

print(df)

plt.plot(df["Values"])
plt.show()