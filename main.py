#Starting print
print("In this program I have made a Floyd's triangle pattern.")

#Taking input
rows = int(input("Enter the number of rows: "))
number = 1

#Pattern
for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print(number, end=' ')
        number = number + 1
    print()