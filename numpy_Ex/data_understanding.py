import numpy as np 

marks = np.array([
            [10.5,20,30],
            [20,40.5,50],
            [20,40.6,50]
        ])

# 1D 2D 3D
print("Dimentions:" , marks.ndim)
# Shape or row and column
print("Shape:",marks.shape)
# Cell 
print("total cells:",marks.size)
# Data type 
print("Data Type: ",marks.dtype)

# array printed
print(marks)