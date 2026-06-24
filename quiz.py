import random
import time
gk_questions = [
    {
        "question": "Capital of India?",
        "options": [
            "A. banglore",
            "B. ahemdabad",
            "C. delhi",
            "D. bhopal"
        ],
        "Answer": "C"
    },

    {
        "question": "Father of India?",
        "options": [
            "A. subhash chandra bose",
            "B. mahatma gandhi",
            "C. chandrasekhar azad",
            "D. none of these"
        ],
        "Answer": "B"
    }
]
science_questions = [
    {
        "question": "Chemical formula of water?",
        "options": [
             "A. h2o",
             "B. o2",
             "C. co2",
             "D. none of these"
         ],
         "Answer": "A"
    },
    {
         "question": "Planet closest to Sun?", 
         "options": [
             "A. venus",
             "B. mercury",
             "C. neptune",
             "D. none of these"
         ],
         "Answer": "B"
    }
]

python_questions = [
    {
         "question": "Python keyword for loop?", 
         "options": [  
             "A. loop",
             "B. foreach",
             "C. while",
             "D. for"
         ],
         "Answer": "D"
    },
    {
         "question": "Function to take input?", 
         "options": [
             "A. continue",
             "B. input",
             "C. while",
             "D. none of these"
         ],
          "Answer": "B"
    }
]
best_score = 0
while True:
   score = 0
   wrong = 0
   total_timer = 0
   streak = 0
   print("Choose Category")
   print("1. GK")
   print("2. Science")
   print("3. Python")

   category = input("Enter category: ")
   if category == "1":
      something = gk_questions

   elif category == "2":
      something = science_questions

   elif category == "3":
      something = python_questions

   else:
      print("Invalid Category")
      continue
   random.shuffle(something)
   for item in something:
      start_time = time.time()
      print(item["question"])
      for option in item["options"]:
         print(option)
   
      user_answer = input("Answer: ").upper()
      end_time = time.time()
      if user_answer == item["Answer"]:
         print("Correct 😎")
         score += 1
         print("Score:",score)
      if score > best_score:
         best_score = score
         print("Best Score:", best_score)
         streak += 1
         print("Win Streak:", streak)
         end_time = time.time()
         time_taken = end_time - start_time
         total_timer += time_taken
         print("Question Time:", round(time_taken, 2))
      else:
         print("wrong")
         wrong += 1
         print("Wrong Answers:", wrong)
         print("Correct answer:", item["Answer"])
         best_score = score
         print("Best Score:", best_score)
         streak = 0
         answers = [
         "Can you say that again?",
         "I don't know that yet 😅",
         "Teach me something new"
         ]
         wrong_reply = random.choice(answers)
         print(wrong_reply)
   print("===== RESULT SUMMARY =====")
   print("Score:", score)
   print("Wrong:", wrong)
   print("Total Time:", round(total_timer, 2))
   total_questions = score + wrong
   print("Total Questions:", total_questions)
   if total_questions >0:
      accuracy = (score/total_questions)*100
      print(accuracy,"%")
   else:
      print("No questions attempted")
   if accuracy >= 90:
      print("Excellent")
   elif accuracy >= 75:
      print("Good")
   elif accuracy >= 50:
      print("Average")
   else:
      print("Need Practice")
   atom = input("play again? (yes/no):").lower()
   if atom == "yes":
      continue
   else:
      break

