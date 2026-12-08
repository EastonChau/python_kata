# Exercises: Day 13 on list comprehension
from pprint import pprint

def printCenter(msg):
    print(f"{msg:^50}")

print("")
print('='*50)
printCenter('Exercise D13')
print('='*50)
print("")


# 1. Filter only negative and zero in the list using list comprehension
print('-'*50)
printCenter("1. Show positive integers")
print('-'*50)
numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
print(f"Original list: {numbers}")
print(f"Processed list: {[n for n in numbers if n > 0]}")
print('-'*50)

# 2. Flatten the following list of lists of lists to a one dimensional list :

printCenter("2. Flatten the list of lists")
print('-'*50)
list_of_lists =[[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(f"Original list: {list_of_lists}")
print(f"Processed list: {[i for l in list_of_lists for i in l]}")
print('-'*50)

# 3. Using list comprehension create the following list of tuples:
# [(0, 1, 0, 0, 0, 0, 0),
# (1, 1, 1, 1, 1, 1, 1),
# (2, 1, 2, 4, 8, 16, 32),
# (3, 1, 3, 9, 27, 81, 243),
# (4, 1, 4, 16, 64, 256, 1024),
# (5, 1, 5, 25, 125, 625, 3125),
# (6, 1, 6, 36, 216, 1296, 7776),
# (7, 1, 7, 49, 343, 2401, 16807),
# (8, 1, 8, 64, 512, 4096, 32768),
# (9, 1, 9, 81, 729, 6561, 59049),
# (10, 1, 10, 100, 1000, 10000, 100000)]

printCenter("3. List exponentiation")
print('-'*50)

def power(b):
    return (b,) + tuple(b**p for p in range(6))

list_of_tuples = [power(base) for base in range(11)]

pprint(list_of_tuples, width=50)
print('-'*50)

# 4. Flatten the following list to a new list:
#countries = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]


printCenter("4. Flatten the country list")
print('-'*50)
print("Original list:")
list_of_lists = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
pprint(list_of_lists, width=50)
print("Processed list:")
pprint([[lst[0][0].upper(), lst[0][0][0:3].upper(), lst[0][1].upper()] for lst in list_of_lists], width=50)
print('-'*50)

# 5. Change the following list to a list of dictionaries:

printCenter("5. Change lists to dictionaries")
print('-'*50)

print("Original list:")
list_of_lists = [[('Finland', 'Helsinki')], [('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]

pprint(list_of_lists, width=50)

list_of_dicts = [{'country': tup[0].upper(), 'city': tup[1].upper()} for lst in list_of_lists for tup in lst]
print("Processed list:")
pprint(list_of_dicts, sort_dicts=False, width=50)
print('-'*50)


# 6. Change the following list of lists to a list of concatenated strings:

printCenter("6. Concatenate names")
print('-'*50)
names = [[('Asabeneh', 'Yetayeh')], [('David', 'Smith')], [('Donald', 'Trump')], [('Bill', 'Gates')]]
print("Original list:")
pprint(names, width=50)
print("Processed list:")
pprint([" ".join(tup) for lst in names for tup in lst], width=50)
print('-'*50)
print("")