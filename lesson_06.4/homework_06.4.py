lst = input("Enter a list: ").split()
count = 0
for i in lst:
    num = int(i)
    if num % 2 == 0:
        count += num
print(count)

