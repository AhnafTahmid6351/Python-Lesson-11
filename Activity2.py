n = int(input("enter number of rows:"))
print("Floyd's triangle")
l = 1
for i in range(n):
    for j in range (i+1):
        print(l, end=" ")
        l = l+1
    print()