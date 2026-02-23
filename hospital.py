import numpy as np

temp = np.array([[98.6, 99.1, 100.2],
                 [101.0, 100.5, 99.8],
                 [97.9, 98.4, 98.6],
                 [102.1, 101.3, 100.8],
                 [99.5, 99.7, 100.0]])

# Average temperature per patient
avg_temp = np.mean(temp, axis=1)

# Fever detection
fever = temp > 100

# Transpose
day_wise = temp.T

print("Average Temp:", avg_temp)
print("Fever Matrix:\n", fever)
print("Day-wise Data:\n", day_wise)