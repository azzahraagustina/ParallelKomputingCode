# SIMD = Single Instruction Multiple Data
import numpy as np

data = np.array([1,2,3,4,5])
result = data * 2   # satu instruksi, banyak data

print("SIMD Result:", result)