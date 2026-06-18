# from functools import reduce

# numbers = [12, 45, 7, 89, 23]
# largest = reduce(lambda a, b: a if a > b else b, numbers)
# print(largest)


# from functools import reduce

# chars = ['P', 'y', 't', 'h', 'o', 'n']
# word = reduce(lambda a, b: a + b, chars)
# print(word)


# from functools import reduce

# nums = [1, 2, 3, 4, 5]
# total = reduce(lambda a, b: a + b, nums)
# print(total)


# nums = [12, 45, 7, 89, 23]
# largest = reduce(lambda a, b: a if a > b else b, nums)
# print(largest)


# chars = ['P', 'y', 't', 'h', 'o', 'n']
# word = reduce(lambda a, b: a + b, chars)
# print(word)


# nums = [2, 3, 4, 5]
# product = reduce(lambda a, b: a * b, nums)
# print(product)


# nums = [1, 2, 3]
# total = reduce(lambda a, b: a + b, nums, 10)  # starts at 10
# print(total)


from functools import reduce
nums=[1,2,3,4]
total= reduce(lambda x,y:x+y,nums,10)
print(total)