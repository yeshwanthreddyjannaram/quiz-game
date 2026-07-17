# ==========================================
# Import Required Modules
# ==========================================
import json
import os
import random

# ==========================================
# File Paths
# ==========================================
FILE_PATH = os.path.join(os.path.dirname(__file__), "questions.json")

HIGH_SCORE_PATH = os.path.join(os.path.dirname(__file__),"highscore.json")

questions=[]

# ==========================================
# Load Questions from JSON File
# ==========================================
def load_questions():
    global questions
    try:
        with open(FILE_PATH,"r") as file:
            questions=json.load(file)
            
    except  (FileNotFoundError, json.JSONDecodeError):
        
        questions = []
        
load_questions()

highscore=0

# ==========================================
# Load High Score from JSON File
# ==========================================
def load_highscore():
    global highscore
    try:
        with open(HIGH_SCORE_PATH,"r") as file:
            data=json.load(file)
            highscore=data["highscore"]
    except (FileNotFoundError,json.JSONDecodeError):
        highscore=0
        
load_highscore()

# ==========================================
# Save High Score to JSON File
# ==========================================
def save_highscore():
     with open(HIGH_SCORE_PATH,"w") as file:
         json.dump({"highscore":highscore}, file, indent=4)
    
# ==========================================
# Display Current High Score
# ==========================================
def view_highscore():
    global highscore
    print("=============================")
    print("High Score :",highscore)
    print("=============================")

# ==========================================
# Reset High Score
# ==========================================    
def reset_highscore():
    global highscore
    highscore=0
    save_highscore()
    print("HIGH SCORE RESET SUCCESSFULLY!")
 
 # ==========================================
# Update High Score if Player Beats It
# ==========================================   
def add_highscore(score):
    global highscore

    if score>highscore:
        highscore=score
        save_highscore()
        print("NEW HIGH SCORE")
 
# ==========================================
# Start Quiz
# ==========================================       
def start_quiz():
    if not questions:
        print("NO QUESTIONS AVAILABLE")
        return
    # Shuffle questions randomly before starting
    random.shuffle(questions)
    score=0
    wrong=0
    
    for question in questions:
        print(question["question"])
        # Display each question and options
        for key,value in question["options"].items():
            print(key,":",value)
        # Get user's answer    
        user = input("ENTER THE OPTION (A/B/C/D): ").strip().upper()
        # Check whether the answer is correct
        if question["answer"]==user:
            print("✅ CORRECT ANSWER")
            score+=1
            
        else:
            print("❌ WRONG ANSWER")
            print("Correct Answer:",question["answer"],"-",question["options"][question["answer"]])
            wrong+=1
            
        print("-------------------------------------------------------")
    # Update high score if needed
    add_highscore(score)
    # Show quiz result summary
    print("========== RESULT ==========")
    print("Correct Answers :", score)
    print("Wrong Answers   :", wrong)
    print("Final Score     :", f"{score}/{len(questions)}")
    print("Highscore :",highscore)
    print("=============================")
    
# ==========================================
# Main Menu
# ==========================================   
while True:
    print("\n========== QUIZ APPLICATION ==========")
    # Display menu options
    print("1. Start Quiz")
    print("2. View High Score")
    print("3. Reset High Score")
    print("4. Exit")
    # Execute user's selected option
    choice = input("Enter your choice: ")

    if choice == "1":
        start_quiz()

    elif choice == "2":
        view_highscore()

    elif choice == "3":
        reset_highscore()

    elif choice == "4":
        print("Thank you for using Quiz Application!")
        break

    else:
        print("Invalid choice.")
    
            
        
    