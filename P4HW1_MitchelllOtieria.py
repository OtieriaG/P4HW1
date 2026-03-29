# Name: Otieria Mitchell
# Date: 3/29/2026
# Assignment: P4HW1 - Score List and Grade Calculator
# Description: This program ask the user how many scores they want to enter and collects each score. 

# Pseudocode:
# 1. Create an empty list to store scores
# 2. Ask user how many scores they want to enter
# 3. Use a loop to collect scores
# 4. Check each score is between 0 and 100
# 5. If invalid, ask again
# 6. Add valid scores to list
# 7. Find and remove lowest score
# 8. Calculate average
# 9. Determine letter grade
# 10. Display results

scores = []
num_scores = int(input("How many scores do you want to enter? "))
for i in range(1, num_scores + 1):
    score = float(input(f"Enter score #{i}: "))
    
    while score < 0 or score > 100:
        print("\nINVALID Score entered!!!!")
        print("Score should be between 0 and 100")
        score = float(input(f"Enter score #{i} again:  "))
    
    scores.append(score)
    
lowest = min(scores)
scores.remove(lowest)

average = sum(scores) / len(scores)

if average >= 90:
    grade = "A"
elif average >= 80:
    grade = "B"
elif average >= 70:
    grade = "C"
elif average >= 60:
    grade = "D"
else:
    grade = "F"
    
print("\n-------------Results----------")
print(f"Lowest Score  : {lowest:.1f}")    
print(f"Modified list : {scores}")  
print(f"Scores Average: {average:.2f}")  
print(f"Grade         : {grade}")  
print("---------------------------------")