grades = []
x = int(input("How many grades are you entering? "))
for i in range(1,x+1):
  grades.append(int(input(f"Enter grade #{i}:")))
average_grade = sum(grades)/len(grades)
max_grade = max(grades)
min_grade = min(grades)
print(f"Grades: {grades}, Average: {average_grade:.2f}, Minimum: {min_grade}, Maximum: {max_grade}")
