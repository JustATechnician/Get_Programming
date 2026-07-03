
"""
name_1 = "Nathan"
name_2 = "Becker"
names = (name_1, name_2)
print(names)
print(names[0])
"""

# Week 5 Quiz ----------------------------------------------
# 1 ------------------------------------
n = 2
while n <= 6:
    n = n + 2
    print(n)

# 3 ------------------------------------
n = 30
while n >= 10:
    print(n)
    n = n - 5

# 5 ------------------------------------
result = None
for value in [8, 3, 91, 13, 49, 19]:
    if result is None or value <= result:
        result = value
print(result)

# 6 ------------------------------------
result = 0
for value in [11, 21, 7, 23, 20, 8]:
    result = result + value
print(result)

# 7 ------------------------------------
count = 0
for value in [22, 4, 11, 3, 17]:
    count = count + 1
print('Count:', count)


# 8 ------------------------------------
values = [13, 65, 11, 34, 58]
smallest = None
for value in values:
    if smallest is None or value < smallest:
        smallest = value
print(smallest)

values = [13, 65, 11, 34, 58]
smallest = None
for value in values:
    if smallest is None or value > smallest:
        smallest = value
print(smallest)

values = [13, 65, 11, 34, 58]
smallest = None
for value in values:
    if smallest is None or value >= smallest:
        smallest = value
print(smallest)

values = [13, 65, 11, 34, 58]
smallest = None
for value in values:
    if smallest is None or value == smallest:
        smallest = value
print(smallest)

# 9 ------------------------------------
def compute(n, m):
    i = n
    sum = 0
    while i < m:
        sum = sum + i
        i = i + 1
    return sum

number = compute(8,11)
print(number)

# 10 -----------------------------------
i = 5
while i >= 0:
    print(i)
    i = i - 1
