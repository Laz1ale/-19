import numpy as np

class EvenIterator:
    def __init__(self, chislo):
        self.chislo= chislo
        self.current = 2

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.chislo:
            raise StopIteration
        value = self.current
        self.current += 2
        return value


for x in EvenIterator(17):
        print(x)

class ReverseList:
    def __init__(self, data):
        self.data= data

    def __iter__(self):
        return self

    def __next__(self):
        return self.data[::-1]

arr = np.array([3, 7, 1, 9, 4])
max_value = np.max(arr)
print(max_value)

mean_value = np.mean(arr)
print(mean_value)

result = arr[arr > 5]
print(result)

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])
summ = a + b
print(summ)

arr = np.array([1, 2, 3, 4])
new_massive = arr * 3
print(new_massive)



