import math
import random
from math import sqrt
import datetime
import numpy as np
import operator
from math import *


print(math.sqrt(16))
print(math.sin(0))
print(math.pi)


print(sqrt(25))


print(random.randint(1, 100))


lst = [1, 2, 3, 4, 5]
print(random.choice(lst))



lst = [1, 2, 3, 4, 5]
random.shuffle(lst)
print(lst)



print(datetime.datetime.now())



now = datetime.datetime.now()
print(f"Год: {now.year}, Месяц: {now.month}, День: {now.day}")



arr = np.array([1, 2, 3, 4, 5])
print(arr)



a, b = 5, 7
print(operator.add(a, b))  # 12
print(operator.mul(a, b))  # 35


print(sqrt(49))  # 7.0
print(cos(0))    # 1.0