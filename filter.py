# d = {"apple": 100, "banana": 40, "cherry": 150}
# result = dict(filter(lambda item: item[1] > 50, d.items()))
# print(result)


# s = "Hello World"
# vowels = "aeiouAEIOU"
# result = ''.join(filter(lambda ch: ch not in vowels, s))
# print(result)


# nums = [1, 2, 3, 4, 5, 6]
# evens = list(filter(lambda x: x % 2 == 0, nums))
# print(evens)


# words = ["hi", "apple", "go", "banana", "no"]
# long_words = list(filter(lambda w: len(w) > 2, words))
# print(long_words)


# d = {"apple": 100, "banana": 40, "cherry": 150}
# result = dict(filter(lambda item: item[1] > 50, d.items()))
# print(result)


# s = "Hello World"
# vowels = "aeiouAEIOU"
# no_vowels = ''.join(filter(lambda ch: ch not in vowels, s))
# print(no_vowels)


nums = [12, 15, 7, 18, 20, 21, 25]

divisible = list(filter(lambda x: (x % 3 == 0) ^ (x % 5 == 0), nums))
print(divisible)
