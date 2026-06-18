# l = [[1,2],[2,3],[4,5],[5,6]]

# k = list(map(lambda j: list(map(lambda x: x + 5, j)), l))
# print(k)

# m = list(map(lambda sublist: list(filter(lambda x: x % 2 == 0, sublist)), k))
# print(m)

# n= nums = [1, 2, 3, 4, 5]
# squares = list(map(lambda x: x**2, nums))
# print(squares)


# nums = [10, 20, 30]
# stringified = list(map(str, nums))
# print(stringified)


# words = ["apple", "banana", "cherry"]
# lengths = list(map(len, words))
# print(lengths)


# temps_c = [0, 20, 30, 40]
# temps_f = list(map(lambda c: (c * 9/5) + 32, temps_c))
# print(temps_f)


# nested = [[1, 2], [3, 4], [5, 6]]
# add= list(map(lambda sub: list(map(lambda x: x + 10, sub)), nested))
# print(add)


# s = "Python"
# ascii_vals = list(map(ord, s))
# print(ascii_vals)


a=[1,2,3,4]
b=[10,20,30,40]
add= list(map(lambda x,y: x+y,a,b))
print(add)