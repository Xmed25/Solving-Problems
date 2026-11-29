# Problem 01 — Scalar
# Create a scalar containing the value 25. Find its dimensions, shape and size.
import numpy as np
s=np.array(25)
print(s.ndim)
print(s.shape)
print(s.size)

# Problem 02 — Vector
# Create a vector containing integers from 1 to 10. Multiply it by 5.
import numpy as np 
v=np.arange(1,11)
print(v*5)

# Problem 03 — Matrix
# Create a 4 × 3 matrix containing integers from 1 to 12. Find its shape, dimensions and size.
import numpy as np 
m=np.arange(1,13).reshape(4,3)
print(m.shape)
print(m.ndim)
print(m.size)

# Problem 04 — Tensor
# Create a 3D tensor with shape (2, 3, 4) containing integers from 1 to 24.
import numpy as np
t=np.arange(1,25).reshape(2,3,4)
print(t)

# Problem 05 — Vector Operations
# Given:
# a = np.array([10, 20, 30])
# b = np.array([2, 4, 6])
# Calculate addition, subtraction, element-wise multiplication and element-wise division.
import numpy as np
a = np.array([10, 20, 30])
b = np.array([2, 4, 6])
print(a+b)
print(a-b)
print(a*b)
print(a/b)

# Problem 06 — Feature Vectors
# Create a dataset representing five cars using four numerical features: price, speed, weight and horsepower.
import numpy as np
cars=np.array([
  [1000,60,500,745.7],
  [3500,80,400,835.2],
  [4500,60,600,930.1],
  [1300,60,500,695.5],
  [2000,70,600,795.7],
])
print(cars.shape)

# Problem 07 — Image Tensor
# Create a tensor representing 10 RGB images, each with a resolution of 256 × 256 pixels. Find the total number of elements.
import numpy as np
i=np.zeros((10,256,256,3))  #(10 x 256 x 256 x3)
print(i.shape)
print(i.size)
print(i.size//3) # number of pixels (Each pixel has 3 numbers (R, G, B), so to get pixels you divide by 3)












