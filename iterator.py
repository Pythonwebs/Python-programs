li = [1,2,3,4,5]
iterator = iter(li)
print(iterator.__next__())
print(next(iterator))
print(next(iterator))
print(next(iterator))


class mynumber():
    def __iter__(self):
        self.a = 1
        return self
    def __next__(self):
        x = self.a
        self.a +=1
        return x
numbers = mynumber()
print(numbers)
iterator = iter(numbers)
print(iterator.__next__())
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))

