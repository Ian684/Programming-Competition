from math import *
eps = 1e-7
a , b = map(int , input().split())
print(ceil(log(a/b , 2/3)+eps))
