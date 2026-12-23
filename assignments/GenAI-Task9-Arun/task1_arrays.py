import numpy as np

# 1. 1D array of integers from 1 to 10 (stop value exclusive hota hai, isliye 11)
arr_1d = np.arange(1, 11)

# 2. 2D array of shape (3, 3) with values from 1 to 9
arr_2d = np.arange(1, 10).reshape(3, 3)

# 3. Array from Python list
arr_list = np.array([10, 20, 30, 40, 50])

for name, arr in [("arr_1d", arr_1d), ("arr_2d", arr_2d), ("arr_list", arr_list)]:
    print(f"{name}: shape={arr.shape}, dtype={arr.dtype}")
    print(arr)
    print("-" * 30)