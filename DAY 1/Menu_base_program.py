employee_skills = ["Python","Java","DA","Sql","Git"]

while True:
    print("\n===================")
    print("Employee skills management")
    print("========================")
    print("1. Display Skills")
    print("2. Add Skills")
    print("3. Insert Skills")
    print("4. Update Skills")
    print("5. Remove Skills")
    print("6. Search Skills")
    print("7. Count Skills")
    print("8. Sort Skills")
    print("9. Reverse Skills")
    print("10. Copy Skills")
    print("11. Clear Skills")
    print("12. Exit")

    choice=int(input("Enter you choice: "))

    if choice ==1:
        for skills in employee_skills:
            print(skills)
    if choice ==2:
        skill = int(input("Enter the skill to add")) 
        employee_skills.append(skill)

    if choice == 3:
        position=int(input("Enter Position to enter skill"))
        skill=input('Enter skill to insert')   
        employee_skills.insert(position,skill)

    if choice == 4:
        Old_skill=input("Enter skill to update")  
          

