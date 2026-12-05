import numpy as np 

prices = np.array(["100","200","300"])
# print(prices.dtype) #<U3 -> unicode3 -> str
cleaned = prices.astype(int)

print(np.sum(cleaned))


# ndim -> dimensions
# shape -> rows/columns
# size -> total cells 
# dtype -> data type 
# astype(float)
# sum