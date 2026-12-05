NAME:JAYDEN SPIFF
COHORT D
brief chosen = QUIZ GAME
LINK=https://lovable.dev/projects/9caa435b-0f3b-4fa6-ae1f-710fd8321a70?magic_link=mc_1fa9733e-4816-4c24-9ade-2f9e73bfecf8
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
if percentage==100:
    print("You got a perfect score of 100%!")
#80% or more counts as a pass.
elif percentage>=80:
    print("You passed with a score of", percentage, "%. ")
else:
    print("You failed with a score of", percentage, "%.")
NAME: JAYDEN SPIFF
COHORT D
How to run open in VS code and press Run then type the answers in.
Quiz Game:READ ME
START
SET score=0
OUTPUT intro message("getting everything gets you a score of 100%" )
#QUESTION 1
INPUT answer, remove extra spaces, make uppercase
IF answer == "INTEGRATED DEVELOPMENT ENVIRONMENT" THEN
    score=score+1
    OUTPUT("Correct!")
ELSE
    OUTPUT("Incorrect! The correct answer is: INTEGRATED DEVELOPMENT ENVIRONMENT")
#QUESTION 2
INPUT answer, remove extra spaces, make uppercase
IF answer == "CAPTCHA" OR answer == "RATE LIMITING" OR answer == "CONTENT FILTERING" THEN
    score=score+1
    OUTPUT("Correct!")
ELSE
    OUTPUT("Incorrect! The correct answers are: CAPTCHA, RATE LIMITING, AND CONTENT FILTERING.")
#QUESTION 3
INPUT raw, remove extra spaces
IF raw is not made of digits only
    OUTPUT "please enter a number using digits like 1,2. Words and negative numbers are not allowed."
ELSE
   number = convert raw to integer
   IF number=8 THEN
       score=score+1
       OUTPUT("Correct!")
   ELSE
       OUTPUT("Incorrect! The correct answer is: 8")
#QUESTION 4
INPUT answer, remove extra spaces, make uppercase
IF answer == "CUSTOMER RELATIONSHIP MANAGEMENT" THEN
    score=score+1
    OUTPUT("Correct!")
ELSE
    OUTPUT("Incorrect! The correct answer is: CUSTOMER RELATIONSHIP MANAGEMENT")
#QUESTION 5
INPUT answer, remove extra spaces, make uppercase
IF answer == "ENTERPRISE RESOURCE PLANNING" THEN
    score=score+1
    OUTPUT("Correct!")
ELSE
    OUTPUT("Incorrect! The correct answer is: ENTERPRISE RESOURCE PLANNING")
#Calculation
percentage=score/5*100
#Final decision
OUTPUT score
IF percentage= 100
    OUTPUT("Excellent! You got a perfect score of 100%!")
ELSE IF percentage >= 80
    OUTPUT("Great job! You scored " + percentage + "%.")
ELSE
    OUTPUT("Keep trying! You scored " + percentage + "%.")
END
TEST TABLE 
TEST 1:Normal(all correct)
Typed: INTEGRATED DEVELOPMENT ENVIRONMENT
Typed: CAPTCHA
Typed: 8
Typed: CUSTOMER RELATIONSHIP MANAGEMENT
Typed: ENTERPRISE RESOURCE PLANNING
Output: 5 out of 5, perfect score of 100%
TEST 2
BOUNDARY TEST
4 right 1 wrong
Typed: INTEGRATED DEVELOPMENT ENVIRONMENT
Typed: CAPTCHA
Typed: EIGHT
Typed: CUSTOMER RELATIONSHIP MANAGEMENT
Typed: ENTERPRISE RESOURCE PLANNING
Output: 4 out of 5, score of 80%
TEST 3
LOW BOUNDARY TEST
3 right 2 wrong
Typed: INTEGRATED DEVELOPMENT ENVIRONMENT
Typed: CAPTCHA
Typed: 8
Typed: CUSTOMER RESOURCE MANAGEMENT
Typed: ENTERPRISE RELATIONSHIP PLANNING
Output: 3 out of 5, score of 60.0%
TEST 4
BAD INPUT TEST
EIGHT for bits, other 4 right 
Expected:
error message, then 80.0%, passed
TEST 5
Bad Input Test
-5 for bits, other 4 right
Expected:
error message, then 80.0%, passed
I pasted my code on LOVABLE AI and told it to add black and red color design to the app. Here is the link to the code:
https://lovable.dev/projects/9caa435b-0f3b-4fa6-ae1f-710fd8321a70?magic_link=mc_1fa9733e-4816-4c24-9ade-2f9e73bfecf8
The quiz game has been made and after it was tested, i gave it a prompt to add black and red color design to the app then i also prompted the lovable AI that when i get an answer right it should flawless victory and when i fail a question like a thunder buzz.
PART 3
1 The parts i can recognise in the app is the condition put for the byte question where it was said not to use words but numbers like 1,2 e.t.c.
Nothing i put disappeared or changed actually.
The app never gave a different answer from the codes i gave it after i tried series of different answers it all said wrong so i knew it stuck to the code given. I tried several wrong answers and the app marked every one wrong matching my code.
The LOVABLE AI didn't add anything i didn't ask for only when i was doing the color and at first i didn't specify the color i wanted it gave me it's own preference which i later changed to my preference.
Who would actually use this app? Students in school who may have a problem learning then it can be used as a faster medium for learning and also promoting fun learning
What would i need to change maybe add more questions then add prizes for winners to encourage learning and give students with learning disabilities easy access to easy learning like the quiz game and also a fun way of learning.
https://lovable.dev/projects/9caa435b-0f3b-4fa6-ae1f-710fd8321a70?magic_link=mc_1fa9733e-4816-4c24-9ade-2f9e73bfecf8
AI_USE.Md
I used LOVABLE AI to make the quiz game
PROMPTS
Make app black and red for color
Make app show thunderbolt for when i fail a question
Show flawless victory for when i get a question correct
<img width="540" height="1158" alt="Screenshot 2026-12-04 142555" src="https://github.com/user-attachments/assets/11c9f443-47c0-427a-a48f-889d933ce621" />
<img width="610" height="269" alt="Screenshot 2026-12-04 160102" src="https://github.com/user-attachments/assets/3312b987-3453-49c5-8395-43241158785d" />
<img width="405" height="278" alt="Screenshot 2026-12-04 155904" src="https://github.com/user-attachments/assets/6797f126-2adf-4401-b3a1-cd5f22699d6f" />

