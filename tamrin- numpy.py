import numpy as np
#print a=np.array([[1,2,3],
#             [4,5,6]])
# print(a.shape)

# a=np.array([[1,2,3,4],[5,6,7,8],[9,10,11,12]])
# print(a)
# a =np.array([1,2,3,4,5,6])
# print(a)
# print(a[0])
# a[0]=10
# print(a)
# print(a[:3])

# b=a[:3]
# print(b)
# b[0]=40
# print(a)

# a=np.array([[1,2,3,4],[5,6,7,8],[9,10,11,12]])
# # print(a[1,3])
# # print(a.ndim)
# # print(a.shape)
# # print(len(a.shape)==a.ndim)
# print(a.size)
# #تابع product از کتابخونه  math ضرب تمام عناصر را انجام میده
# import math
# print (a.size == math .prod(a.shape))

# print (a.dtype)

# print(np. zeros(2))
# print(np.ones(2))
# print(np.empty(2))
# print(np.arange(4))
# print(np.arange(2,9,2))
# print(np.linspace(0,10,5))

# x= np.ones(2,dtype=np.int64)
# print(x)

# arr= np.array([2,1,5,3,7,4,6,8])
# print(np.sort(arr))
# a=np.array([1,2,3,4])
# b=np.array([5,6,7,8])
# print(np.concatenate((a,b)))

# x=np.array([[1,2],[3,4]])
# y=np.array([[5,6]])
# print(np.concatenate((x,y),axis=0))

# array_example=np.array([[[0,1,2,3],
#                         [4,5,6,7]],

#                         [[0,1,2,3],
#                          [4,5,6,7]],

#                          [[0,1,2,3],
#                           [4,5,6,7]]])
# print(array_example.ndim)
# print(array_example.size)
# print(array_example.shape)

# a=np.arange(6)
# print(a)
# b=a.reshape(3,2)
# print(b)
# np.reshape(a,shape=(1,6),order='c')


# a=np.array ([1,2,3,4,5,6])
# print(a)
# a2=a[np.newaxis, :]
# print(a2.shape)

# row_vector=a[np.newaxis, :]
# print(row_vector.shape)


# a=np.array([1,2,3,4,5,6])
# print(a.shape)
# b=np.expand_dims(a,axis=1)
# print(b.shape)
# c=np.expand_dims(a,axis=0)
# print(c.shape)

data= np.array([1,2,3])
print(data[1])
print(data[0:2])
print(data[1:])
print(data[-2:])

a=np.array([[1,2,3,4],[5,6,7,8],[9,10,11,12]])
print(a[a<5])

five_up=(a>=5)
print(a[five_up])

divisible_by_2=a[a%2==0]
print(divisible_by_2)


c=a[(a>2)&(a<11)]
print(c)


five_up=(a>5)|(a==5)
print(five_up)

a=np.array([[1,2,3,4],[5,6,7,8],[9,10,11,12]])
b=np.nonzero(a<5)
print(b)