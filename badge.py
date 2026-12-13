print("hello world")

numbers = (1,5,3)
print(numbers)
for n in numbers:
    print(n + 100)


bigger_numbers = []
for n in numbers:
    bigger_numbers.append(100 + n)

print(bigger_numbers)

total=0
for n in numbers:
    total += n

print(total)
