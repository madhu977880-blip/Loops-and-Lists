# Program 2: Student marks analysis using lists

names = []
marks = []

for i in range(10):
    name = input(f"Enter name of student {i + 1}: ")
    score = float(input(f"Enter marks of {name}: "))
    names.append(name)
    marks.append(score)

top_index = marks.index(max(marks))
low_index = marks.index(min(marks))
average = sum(marks) / len(marks)
above_average = sum(1 for score in marks if score > average)

print("\n--- Student Marks Report ---")
print(f"Topper: {names[top_index]} ({marks[top_index]:g})")
print(f"Lowest scorer: {names[low_index]} ({marks[low_index]:g})")
print(f"Class average: {average:.2f}")
print(f"Students scoring above average: {above_average}")
