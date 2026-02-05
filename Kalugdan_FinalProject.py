#Kalugdan, Luis Gabriel S. 
#Y3L
#2024-07527

def menuprint(): #Create a function for printing the menu
     print("Who Wants to be a Millionaire! ")
     print("[1] View Rules and Leaderboards")
     print("[2] Choose difficulty and Play Game")
     print("[3] Save to Leaderboards")
     print("[0] Exit") 
def ruleprint(): #Create a function for printing the rules
    print("\n--- Rules ---")
    print("1. You can only answer in capital letters. Answering in small letters will mark you incorrect")
    print("2. There are 2 lifelines available. '2x' allows you to reanswer the question if you are incorrect in the first place.")
    print("'50/50' removes 2 of the wrong option.")
    print("3. You can only use one lifeline per question")
    print("4. You can only use '2x' and '50/50' lifelines once")
    print("5. You can only play the game once")
    print("6. Save to leaderboards once finished to earn a placement")
def viewleaderboards(): #Create a function for viewing the leaderboards
    import filefunctions #access the filefunctions
    leaderboard = filefunctions.load_leaderboard_from_file() #create the leaderboard list by accessing load_leaderboard_from_file function 
    filefunctions.view_leaderboards(leaderboard) #perform the view_leaderboards function in the filefunctions

def main(): #The main function
    import random
    import filefunctions
    leaderboard = filefunctions.load_leaderboard_from_file() #create the leaderboard list by accessing load_leaderboard_from_file function 
    game = True
    questions = []
    score = 0
    x = True
    z = True
    while True: #create while loop
        fifty = True #set 50/50 lifeline to true 
        TwoEX = True #set 2x lifeline to true 
        menuprint() #print menu 
        n = str(input("Enter a number: ")) #Enter user choice
        if n == "1": #if the user wants to view the leaderboards and rules
            ruleprint()
            viewleaderboards()
        elif n == '2': #if the user wants to choose the difficutly and play the game 
            if game == True: #Make sure that the user has not played the game 
                print("1- Easy")
                print("2- Medium")
                print("3- Hard")
                while z == True:
                    choice = input("Enter choice of difficulty: ") 
                    if choice == "1": 
                        questions = filefunctions.load_easyquestions() #assign the easy questions to the questions list from the QuestionsEasy File
                        prize = 50000 #set prize for easyquestion
                        break #stop the loop
                    elif choice == '2':
                        questions = filefunctions.load_midquestions() #assign the medium questions to the questions list from the QuestionsMid File
                        prize = 100000 #set prize for medium question
                        break #stop the loop
                    elif choice == '3':
                        questions = filefunctions.load_hardquestions() #assign the Hard questions to the questions list from the QuestionsHard File
                        prize = 200000 #set prize for hard question
                        break #stop the loop
                    else: #If the user did not choose correctly, repeat 
                        print("enter a valid answer")
                        continue 
                random.shuffle(questions) #shuffle questions
                for i in questions: #iterate over each question in questions list
                    print(i["question"]) #print the question
                    print("A: ", i["options"]["A"]) # Print the optiobns
                    print("B: ", i["options"]["B"])
                    print("C: ", i["options"]["C"])
                    print("D: ", i["options"]["D"])
                    while x == True: #create a while loop to ensure that the user use one lifeline per question
                        ans = str(input("Enter your answer or enter lifeline: "))
                        if ans == "2x": #if user use 2x lifeline 
                            if TwoEX == True:
                                TwoEX = False #Make sure that the user can only use this lifeline once
                                ans = str(input("Enter your answer: "))
                                if ans == i["answer"]: #if answer is correct
                                    score += prize #receive prize
                                    print("You are correct!")
                                    break
                                else: #if incorrect first try 
                                    ans = str(input("Enter your answer: ")) #get answer again 
                                    if ans == i["answer"]: 
                                        score += prize
                                        print("You are correct!")
                                        break
                                    else: #if still incorrect
                                        game = False #Make sure that the user cannot play 
                                        x == False #break from the loop 
                            else: # user has already used lifeline
                                print("You have already used this lifeline")
                                continue
                        elif ans == "50/50": #User uses 50/50 lifeline
                            if fifty == True: #make sure user has not used lifeline
                                incorrect = [] #create a list for incorrect options
                                correct = i["answer"] 
                                for j in i["options"]: #iterate over the options
                                    if j != i["answer"]: #place incorrect options to the incorrect list 
                                        incorrect.append(j)
                                selected = [correct, random.choice(incorrect)] #create a list for the selected options (1 correct and 1 random incorrect )
                                print("Remaining options:", ", ".join(selected)) 
                                ans = str(input("Enter your answer or enter lifeline: "))
                                if ans == i["answer"]: #if answer is correct
                                    fifty = False
                                    score += prize
                                    print("You are correct!")
                                    break
                                else: #if answer is wrong 
                                    print("You are incorrect. The correct answer is", i["answer"])
                                    game = False #make sure the user cant play the game again
                                    x = False #break from the loop
                            else: #user already used lifeline
                                print("You have already used this")
                                continue 
                        elif ans == i["answer"]: #user answers correct
                            score += prize
                            print("You are correct!")
                            break
                        else: #user answers incorrect
                            print("You are incorrect. The correct answer is", i["answer"]) #print the correct answer
                            game = False #Make sure that the user cant play again
                            x = False #break from the loop
                    if x == False: #stop the for loop if answer is incorrect
                        break
                print("Your prize is $", score) #print score 
                game = False #make sure user cant play again 
            else: #user has already played
                print("You have already played")
        elif n =='3': #user wants to save placement
            import filefunctions #Import function file
            name = input("Enter your name: ").strip() #get the user name 
            filefunctions.save_to_leaderboard(leaderboard, name, score) #Save to the leaderboard file
        elif n == '0': #exit 
            break
        else: #user did not choose from 0,1,2,3
            print("Invalid input")
main() #start main function