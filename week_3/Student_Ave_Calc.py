# Student_Ave_Calc.py
# Calculates the average of three quiz marks and shows whether the student passes or fails.

choice = "y"

# Loop (iteration): keep running while the user chooses "y" to continue.
# .lower() lets the user type either "Y" or "y".
while choice.lower() == "y":

    # Input: ask for the three quiz marks and convert each one to a number (float).
    quiz_1 = float(input("Enter Quiz 1 mark: "))
    quiz_2 = float(input("Enter Quiz 2 mark: "))
    quiz_3 = float(input("Enter Quiz 3 mark: "))

    # Process: add the three marks and divide by 3 to get the average, then display it.
    average = (quiz_1 + quiz_2 + quiz_3) / 3
    print("Average mark:", round(average, 2))

    # Selection: an average of 50 or more is a pass, otherwise it is a fail.
    if average >= 50:
        print("Result: PASS")
    else:
        print("Result: FAIL")

    # Ask whether to enter another student's marks. Any answer other than Y/y ends the loop.
    choice = input("Continue? Select Y/N: ")

print("Program Ended")
