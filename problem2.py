def calculate_grade_report():

    grades = []

    print("--- Student Grade Input ---")
    print("Enter grades one by one (0 to 100). Enter -1 to stop and generate the report.")

    while True:
        try:
            user_input = input("Input Grade : ")
            grade = float(user_input)

            if grade == -1:
                break

            if 0 <= grade <= 100:
                grades.append(grade)

            else:

                print(f"Grade {grade} is out of range (0-100) and will be ignored for calculation.")

        except ValueError:
            print("Invalid input. Please enter a number for the grade or -1 to stop.")

    # Check if any valid grades were entered
    if not grades:
        print("\n--- Report ---")
        print("No valid grades were entered. Cannot calculate average or point grade.")
        return

    average_grade = sum(grades) / len(grades)

    point_grade = ((100 - average_grade) + 10) / 10

    average_grade_rounded = round(average_grade, 2)
    point_grade_rounded = round(point_grade, 2)

    # --- Determine Letter Grade and Remarks ---

    remarks = "Not between 0 and 100"

    if average_grade_rounded < 0 or average_grade_rounded > 100:
        remarks = "Out of range or Invalid"

    elif average_grade_rounded == 100:
        remarks = "Passed - Excellent"
    elif average_grade_rounded >= 90:

        if point_grade_rounded <= 2.00:
            remarks = "Passed - Very Good"
        elif point_grade_rounded <= 1.00:
            remarks = "Passed - Excellent"
        else:
            remarks = "Passed - Very Good"

    # Re-implementing remarks strictly based on the AVERAGE column ranges
    if 0 <= average_grade_rounded < 50:
        if average_grade_rounded == 0:
            remarks = "No such grade"
        elif average_grade_rounded < 50:
            remarks = "Failed"
    elif average_grade_rounded < 75:

        remarks = "Failed"
    elif average_grade_rounded < 80:

        remarks = "Passed - Satisfactory"
    elif average_grade_rounded < 85:

        if point_grade_rounded <= 3.00:
            remarks = "Passed - Satisfactory"
        else:
            remarks = "Passed - Good"
    elif average_grade_rounded < 90:

        if point_grade_rounded <= 2.50:
            remarks = "Passed - Good"
        else:
            remarks = "Passed - Average"
    elif average_grade_rounded < 100:

        if point_grade_rounded <= 2.00:
            remarks = "Passed - Average"
        else:
            remarks = "Passed - Very Good"
    elif average_grade_rounded == 100:
        remarks = "Passed - Excellent"
    else:
        remarks = "Out of range or Invalid"
    if "Excellent" in remarks:
        letter_grade = "A"
    elif "Very Good" in remarks:
        letter_grade = "B+"
    elif "Average" in remarks or "Good" in remarks:
        letter_grade = "B"
    elif "Satisfactory" in remarks:
        letter_grade = "C"
    elif "Failed" in remarks:
        letter_grade = "F"
    elif "Dropped" in remarks:
        letter_grade = "W"  # Withdrawn
    else:
        letter_grade = "N/A"

    # --- Display Output ---

    print("\n--- Student Grade Report ---")
    print(f"Average Grade : {average_grade_rounded}")
    print(f"Point Grade   : {point_grade_rounded}")
    print(f"Letter Grade  : {letter_grade}")
    print(f"Remarks       : {remarks}")
    print("----------------------------")


# Run the function
if __name__ == "__main__":
    calculate_grade_report()