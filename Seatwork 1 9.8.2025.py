# Number oneeeeeeeeeeeeeeeeeeeeee

numbers = [10,20,30,40,50]

print("First Element = ", numbers[0])
print("Second Element = ", numbers[4])

numbers[1] = 25
numbers.append(60)

print("Updated list: ", numbers)

# NUMBER TWOOOOOOOOOOOOOO

fruits = ["apple", "banana", "cherry", "mango"]

fruits.insert(2, "orange")
fruits.remove("banana")

print(fruits)

removefruit = input("Enter a fruit name to remove: ")

if removefruit in fruits:
    fruits.remove(removefruit)
    print("After removing", removefruit, ":", fruits)
else:
    print("that kind of fruit doesnt exist in the list")


# NUMBERRRRRRRRRRRR THREEEEEEEEEEEEEEEEE

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print("Squared:", end=" ")
for number in numbers:
    print(number * number, end=" ")
print()

ask = int(input("What number do you want to find in the list: "))
found = False
for number in numbers:
    if number == ask:
        found = True
        break

if found:
    print(ask, "found in the list!")
else:
    print(ask, "not found in the list!")    

# NUMBERRRRRR FOURRRRRR

grades = []

print("Enter 5 student grades:")

grades.append(int(input("Grade 1: ")))
grades.append(int(input("Grade 2: ")))
grades.append(int(input("Grade 3: ")))
grades.append(int(input("Grade 4: ")))
grades.append(int(input("Grade 5: ")))

print("Grades:", grades)

average = sum(grades) / len(grades)
print("Average:", average)

print("Highest:", max(grades))
print("Lowest:", min(grades))