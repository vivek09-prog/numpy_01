import numpy as np
# vector
vector = np.array([1,2,3,4])
print('Vector: ',vector)

# matrix
matrix = np.array([[1,2,3],[4,5,6]])
print('Matrix: \n', matrix)

# Tensor
tensor = np.array([[[2,3],[4,5]],
                    [[6,7],[8,9]]])
print('Tensor:\n',tensor)

#properties of array 

arr = np.array([[1,2,3,4] ,
                [5,6,7,8]])

print('shape ', arr.shape)
print('dimension ', arr.ndim)
print('size ', arr.size)
print('DType ', arr.dtype)

#array reshape

arr = np.arange(12)
print(arr)

Reshaped = arr.reshape([3,4])
print('reshaped' ,Reshaped)

# flattened
flattend = Reshaped.flatten()
print('flattened',flattend)

#Transpose
trans = Reshaped.transpose()
print('transposed',trans)