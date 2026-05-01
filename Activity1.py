#Take input
print("Half Pyramid pattern of stars (*):")
n = int(input("enter number of rows:"))
#Outer loop to hnadle number of rows
for i in range(n):
    #inner loop to hand number of column
    for j in range (i+1):
        #display result)
        print("* ", end="")
    print()