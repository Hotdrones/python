numbers = []
found=False
limit = int(input("enter limit for array: "))

for i in range(0, limit):
    enter = int(input("enter number: "))
    numbers.append(enter)
search=int(input("enter number to search:"))
for i in range(1 , limit):
    if numbers[i] == search:
        found=True
        count=i
        break
if found:
       print(numbers[count],"found:at count",count)
else:
 print("not found")

