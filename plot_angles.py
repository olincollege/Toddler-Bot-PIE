from matplotlib import pyplot as plt
import pandas as pd

df = pd.read_csv('./angle_readings.csv')


plt.figure()
#plt.plot(df["l_angle"])
plt.plot(df["r_angle"])
plt.show()