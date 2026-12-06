numbers1 = [1, 3, 5]
numbers2 = [2, 4, 6]
result = map(lambda x, y: x + y, numbers1, numbers2)
print("Addition of two numbers")
print(list(result))

nums = [1, 2, 3, 4, 5]

def square(n):
    return n*n
squarelist = list(map(square, nums))
print("Square of numbers in list")
print(squarelist)