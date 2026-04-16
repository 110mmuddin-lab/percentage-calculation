# take marks as input from the user
print("Enter marks obtained in 4 subjects:")
math = int(input("math: "))
science = int(input("science: "))
english = int(input("english: "))
hindi = int(input("hindi: "))
# lets calculate the percentage of marks
sum = math + science + english + hindi
print("sum of math, science, english and hindi is:", sum)
percentage = (sum / 400) * 100
print (end="percentage mark: ")
print(percentage)

