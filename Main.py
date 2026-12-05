score=0
print("getting everything gets you a score of 100%")
#Question 1
#strip() removes extra spaces and upper() makes capital.
answer=input("WHAT IS THE FULL MEANING OF IDE? ").strip().upper()
if answer==("INTEGRATED DEVELOPMENT ENVIRONMENT"):
    score=score+1
    print("Correct!")
else:
    print("Incorrect. The correct answer is INTEGRATED DEVELOPMENT ENVIRONMENT")
#Question 2
answer=input("How do you prevent spamming in a chat application? ").strip().upper() 
#"or" means any one is correct.
if "CAPTCHA" in answer or "RATE LIMITING" in answer or "CONTENT FILTERING" in answer:
    score=score+1
    print("Correct!")
else:
    print("Incorrect. The correct answer is CAPTCHA, RATE LIMITING, AND CONTENT FILTERING.")
#Question 3
raw=input("How many bits are in a byte? ").strip()
# isdigit() is false for negative numbers and words. It is true for positive numbers.
if not raw.isdigit():
    print("please enter a number using digits like 1,2. Words and negative numbers are not allowed.")
else:
    number=int(raw)
    if number==8:
        score=score+1
        print("Correct!")
    else:
        print("Incorrect. The correct answer is 8 bits in a byte.")
#Question 4
answer=input("what is full meaning CRM? ").strip().upper()
if answer==("CUSTOMER RELATIONSHIP MANAGEMENT"):
    score=score+1
    print("Correct!")
else:
    print("Incorrect. The correct answer is CUSTOMER RELATIONSHIP MANAGEMENT")
#Question 5
answer=input("What is the full meaning of ERP? ").strip().upper()
if answer==("ENTERPRISE RESOURCE PLANNING"):
    score=score+1
    print("Correct!")
else:
    print("Incorrect. The correct answer is ENTERPRISE RESOURCE PLANNING")
#score out of 5 questions, times 100 to get percentage.
percentage=score/5*100
print("Your score is:", score, "out of 5")
print("Your percentage is:", percentage, "%")
if percentage==100:
    print("You got a perfect score of 100%!")
#80% or more counts as a pass.
elif percentage>=80:
    print("You passed with a score of", percentage, "%. ")
else:
    print("You failed with a score of", percentage, "%.")