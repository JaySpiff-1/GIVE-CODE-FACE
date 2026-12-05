START
SET score = 0
OUTPUT intro message ("getting everything gets you a score of 100%")

#QUESTION 1
INPUT answer, remove extra spaces, make uppercase
IF answer == "INTEGRATED DEVELOPMENT ENVIRONMENT" THEN
    score = score + 1
    OUTPUT("Correct!")
ELSE
    OUTPUT("Incorrect! The correct answer is: INTEGRATED DEVELOPMENT ENVIRONMENT")

#QUESTION 2
INPUT answer, remove extra spaces, make uppercase
IF answer contains "CAPTCHA" OR "RATE LIMITING" OR "CONTENT FILTERING" THEN
    score = score + 1
    OUTPUT("Correct!")
ELSE
    OUTPUT("Incorrect! The correct answers are: CAPTCHA, RATE LIMITING, AND CONTENT FILTERING.")

#QUESTION 3
INPUT raw, remove extra spaces
IF raw is not made of digits only THEN
    OUTPUT("please enter a number using digits like 1,2. Words and negative numbers are not allowed.")
ELSE
    number = convert raw to integer
    IF number == 8 THEN
        score = score + 1
        OUTPUT("Correct!")
    ELSE
        OUTPUT("Incorrect! The correct answer is: 8")

#QUESTION 4
INPUT answer, remove extra spaces, make uppercase
IF answer == "CUSTOMER RELATIONSHIP MANAGEMENT" THEN
    score = score + 1
    OUTPUT("Correct!")
ELSE
    OUTPUT("Incorrect! The correct answer is: CUSTOMER RELATIONSHIP MANAGEMENT")

#QUESTION 5
INPUT answer, remove extra spaces, make uppercase
IF answer == "ENTERPRISE RESOURCE PLANNING" THEN
    score = score + 1
    OUTPUT("Correct!")
ELSE
    OUTPUT("Incorrect! The correct answer is: ENTERPRISE RESOURCE PLANNING")

#CALCULATION
percentage = score / 5 * 100

#FINAL DECISION
OUTPUT score
IF percentage == 100 THEN
    OUTPUT("Excellent! You got a perfect score of 100%!")
ELSE IF percentage >= 80 THEN
    OUTPUT("Great job! You scored " + percentage + "%.")
ELSE
    OUTPUT("Keep trying! You scored " + percentage + "%.")