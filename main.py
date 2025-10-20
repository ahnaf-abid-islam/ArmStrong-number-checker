# Taking input
check = int(input("Enter a number: "))

# Convert number into string
str = str(check)

# Count letters of string
len = len(str)

# wrting formula of Armstrong
sum = 0 
for x in str:
    sum += int(x) ** len

# Final checking of Armstrong number
if sum == check :
    print("This is an Armstrong number")

else :
    print("This is not an Armstrong number")
