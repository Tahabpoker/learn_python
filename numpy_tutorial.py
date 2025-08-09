# !pip install numpy
import numpy as np

# basic numpy
a = np.array([1,2,3,4,5])
print(a)
print(a[1])
print(a[1:])
print(a[:-2])
print(type(a))


# multidim array 
a_mul = np.array([[1,2,3],
                  [4,5,6],
                  [7,8,9]])

b_mul = np.array([[[1,2,3],
                  [4,5,6],
                  [7,8,9]],
                 [[1,2,3],
                  [4,5,6],
                  [7,8,9]]])

print(a_mul)
print(a_mul.shape)
print(b_mul)
print(b_mul.shape)
print(b_mul.ndim)
print(a_mul.size)
print(b_mul.size)
print(a_mul.dtype)



# data types in numpy.array
a = np.array([
    [1,2,3],
    [4,"hello",6],
    [7,8,9]
])
print(a)
print(a.dtype) # <U21
print(type(a[0][0]))#<class 'numpy.str_'>


b = np.array([
    [1,2,3],
    [4,"5",6],
    [7,8,9]
], dtype=np.float32)
print(b)
print(b.dtype) # float32
print(type(b[0][0])) # <class 'numpy.float32'>

c = { "1":"A"}
d = np.array([
    [1,2,3],
    [4,c,6],
    [7,8,9]
])
print(c)
print(d)
print(d.dtype) # object
print(type(d[0][0])) # <class 'int'>


e = np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
], dtype="<U2") # turn it into a string

print(e)
print(e.dtype)#<U2
print(type(e[1][1]))#<class 'numpy.str_'>


# creating arrays with default values and sequences

a = np.full((2,3,4),9) # (shape), value_to_fill
print(a)

b = np.zeros((3,1,2))
print(b)

c = np.ones((1,2,3))
print(c)

d = np.empty((2,3,4)) # different from np.zero , empty only alocates memory it dosenot initialize value
print(d)

x_values = np.arange(0,1000,3) # 0 to 1000 with step value of 3
print(x_values)

y_values = np.linspace(0,1000,9) # provides evenly spaced values between starting and ending value 
print(y_values)

# NAN and INF
print(np.nan)
print(np.inf)

print(np.nan_to_num) # <function nan_to_num at 0x00000187647999E0>

print(np.isnan(np.nan))
print(np.isinf(np.inf))

print(np.sqrt(-1)) # nan
print(np.array([10])/0) # [inf]

# comparing list and np.array
l1 = [1,2,3,4,5]
l2 = [6,7,8,9,10]

a1 = np.array(l1)
a2 = np.array(l2)

print(l1 * 5) # [1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 1, 2, 3, 4, 5, 1, 2, 3, 4, 5]
print(a1 * 5) # [ 5 10 15 20 25]

print(l1 + l2) # performing operations on list such as '+' is for concatination 
print(a1 + a2) # while performing operations like '+', '-', '*', '/' are for mathematical operations eg. matrix addition etc.
print(a1 * a2)
print(a1 // a2)

a1 = np.array([1,2,3]) # 1X3
a2 = np.array([[1],    # 2X1
               [2]],)
print(a1+a2) # would result in 2X3 matrix 
# this works only because dimensions are compatible (eg. of incompatible dimensions are (3,) and (2,2)) 

# mathematical function in numpy
a = np.array([2,3,4,8])
print(np.sqrt(a)) # [1.41421356 1.73205081 2.         2.82842712] performs square root on each element of array
print(np.sum(a))
print(np.sin(a))
print(np.cos(a))
print(np.tan(a))
print(np.square(a))
print(np.exp(a))
print(np.log10(a))
print(np.log2(a))

# array functions in numpy 

a = np.array([1,2,3])
print(np.append(a,[7,8,9])) # [1 2 3 7 8 9]
print(a) # [1 2 3] # most of the functions donot change the value rather return them 

a = np.append(a,[7,8,9])
a= np.insert(a,3,[4,5,6]) # [1 2 3 4 5 6 7 8 9] # inserting value in array a at position 3
print(a)

print(np.delete(a,2)) # [1 2 4 5 6 7 8 9]
b = np.array([
    [1,2,3],
    [4,5,6]
])
print(b) # [[1 2 3]  [4 5 6]]

print(np.delete(b,1,0)) # [[1 2 3]] # axis 0 = row 
print(np.delete(b,1,1)) # [[1 3] [4 6]] # axis 1=column

# changing shape, structure

a = np.array([
    [1,2,3,4],
    [5,6,7,8],
    [10,11,12,13],
    [17,18,19,20]
])
print(a)
print(a.shape) # (4, 4) 
print(a.reshape(2,8)) # [[ 1  2  3  4  5  6  7  8] [10 11 12 13 17 18 19 20]]
print(a.reshape((16,))) # [ 1  2  3  4  5  6  7  8 10 11 12 13 17 18 19 20]
print(a.reshape((2,2,4)))
# [[[ 1  2  3  4]
#   [ 5  6  7  8]]
#  [[10 11 12 13]
#   [17 18 19 20]]]
print(a.reshape((2,2,2,2)))
# [[[[ 1  2]
#    [ 3  4]]

#   [[ 5  6]
#    [ 7  8]]]

#  [[[10 11]
#    [12 13]]

#   [[17 18]
#    [19 20]]]]

# reshape dosent change the shape permanently it only returns the new one
# resize change the shape

a.resize(2,8)
print(a)
# [[ 1  2  3  4  5  6  7  8]
#  [10 11 12 13 17 18 19 20]]

print(a.flatten()) # flatten retunr the flatten copy of the array 
print(a.ravel()) # ravel only return flatten view of the array
# that means storing and changing the flattened copy of array dosenot change the array eg 
var1 = a.flatten()
var1[1] = 10
print(var1) # [ 1 10  3  4  5  6  7  8 10 11 12 13 17 18 19 20]
print(a)
# [[ 1  2  3  4]
#  [ 5  6  7  8]
#  [10 11 12 13]
#  [17 18 19 20]]

# original array didnot change 
# now using ravel storing and chaning it in another variable changes the original array eg
var2 = a.ravel()
var2[1] = 10
print(var2) # [ 1 10  3  4  5  6  7  8 10 11 12 13 17 18 19 20]
print(a)
# [[ 1 10  3  4]
#  [ 5  6  7  8]
#  [10 11 12 13]
#  [17 18 19 20]]
# original array changed 

ar = [v for v in a.flat]
print(ar) # [np.int64(1), np.int64(2), np.int64(3), np.int64(4), np.int64(5), np.int64(6), np.int64(7), np.int64(8), np.int64(10), np.int64(11), np.int64(12), np.int64(13), np.int64(17), np.int64(18), np.int64(19), np.int64(20)]

# transposing array in numpy

print(a.transpose())
print(a.T)
print(a.swapaxes(0,1))
# all nethods result in same output
# [[ 1  5 10 17]
#  [ 2  6 11 18]
#  [ 3  7 12 19]
#  [ 4  8 13 20]]
#  while swapaxes function is used for higher dimensional array like 50 dim and we only want to swap certain axis


#  joining/merging of 2 arrays of splitting 1 array into 2  
a1 = np.array([
    [1,2,3,4],
    [5,6,7,8]
])
a2=np.array([
    [10,11,12,13],
    [17,18,19,20]
])

a = np.concatenate((a1, a2), axis=0) # 0 for rows
print(a)
# [[ 1  2  3  4]
#  [ 5  6  7  8]
#  [10 11 12 13]
#  [17 18 19 20]]

a = np.concatenate((a1, a2), axis=1) # 1 for column
print(a)
# [[ 1  2  3  4 10 11 12 13]
#  [ 5  6  7  8 17 18 19 20]]

a = np.stack((a1,a2))
print(a)
# [[[ 1  2  3  4]
#   [ 5  6  7  8]]

#  [[10 11 12 13]
#   [17 18 19 20]]]
# stack adds new dim to the array


a = np.vstack((a1,a2))
print(a)
# [[ 1  2  3  4]
#  [ 5  6  7  8]
#  [10 11 12 13]
#  [17 18 19 20]]
# vertcal stacking

a = np.hstack((a1,a2))
print(a)
# [[ 1  2  3  4 10 11 12 13]
#  [ 5  6  7  8 17 18 19 20]]
#horizontal stacking 

a = np.array([
    [1,2,3,4],
    [5,6,7,8],
    [10,11,12,13],
    [17,18,19,20]
])

print(np.split(a,2,axis=0)) # spliting  the array a into 2 on axis 0 (row)
# [array([[1, 2, 3, 4],
#        [5, 6, 7, 8]]),
#  array([[10, 11, 12, 13],
#        [17, 18, 19, 20]])]

print(np.split(a,2,axis=1)) # spliting across column
# [array([[ 1,  2],
#        [ 5,  6],
#        [10, 11],
#        [17, 18]]),
# array([[ 3,  4],
#        [ 7,  8],
#        [12, 13],
#        [19, 20]])]


# aggrate function in numpy

a = np.array([
    [1,2,3,4],
    [5,6,7,8],
    [10,11,12,13],
    [17,18,19,20]
])

print(a.min()) # 1
print(a.max()) # 20
print(a.mean()) # 9.75
print(a.std()) # for standrad deviation # 6.077622890571609
print(a.sum()) # 156
print(np.median(a)) # 9.0

# random in Numpy 
number = np.random.randint(100)
print(number)

number = np.random.randint(90,100) # specifing a range
print(number)

numbers = np.random.randint(2,size=(2,3,4))
print(numbers)
# [[[25 45  6 89]
#   [89 88  4 92]
#   [73 39  7 97]]

#  [[49  2 19 72]
#   [66 79 21 67]
#   [61 50 15 35]]]

#random based on different distribution 
#binomial 
number = np.random.binomial(10,p=0.5,size=(5,10)) # 10 tries probability of 50%
print(number)

number = np.random.normal(loc=170,scale=15,size=(5,10)) # mean is 170 standrad deviation = 15
print(number)

print(np.random.choice([12,23,21,54,12,46])) # chose from these numbers


# save and load arrays in np