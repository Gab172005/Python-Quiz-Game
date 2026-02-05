def view_leaderboards(leaderboards):
    print("\n--- Leaderboard ---") 
    if len(leaderboards) == 0: # Check if the leaderboard is empty
        print("No entries yet.")
    else: # Perform selection sort to sort the leaderboard by score in descending order
        sortedleaderboard = sorted(leaderboards, key=lambda player: player['score'], reverse=True) #use the sorted() function. Each x(player) represents each disctionary(Pair of name)
        # Show each player's rank, name, and score
        rank = 1  # Start ranking from 1
        for player in sortedleaderboard: #iterate over the sorted leaderboards
            print(str(rank) + ". " + player['name'] + " - " + str(player['score'])) #print the rank name and score of each player
            rank += 1  # Increase the rank for the next player
    print("-------------------\n")



# Function to save a player's score to the leaderboard
def save_to_leaderboard(leaderboards, name, score): 
    entry = {"name": name, "score": score} #assign user details
    leaderboards.append(entry) #add details to leaderboards list 
    with open("Leaderboard.txt", "w") as file: #open leaderboard file
        for entry in leaderboards: #iterate over the leaderboards list
            file.write((f"{entry['name']},{entry['score']}\n")) #write the name and score of the user in the Leaderboard.txt
    print(f"Leaderboard saved to {"Leaderboard.txt"}.")
    print(f"Saved {name}'s score of ${score} to the leaderboard.")

def load_leaderboard_from_file():
    leaderboard = [] #create leaderboard list 
    with open("Leaderboard.txt", "r") as file: #read leaderboard.txt file
        for line in file: 
            name, score = line.strip().split(",") #remove all spaces and commas
            leaderboard.append({"name": name, "score": int(score)}) #add name and score of the user to the leaderboard list
    return leaderboard

def load_easyquestions(): #create function for getting the easy questions
    questions = []
    fileReader = open("QuestionsEasy.txt", "r") #Open and read the QuestionsEasy
    lines = fileReader.readlines() #read all lines in QuestionsEasy
    for line in lines[0:]: #Iterate over the lines after the first line
        question, A, B, C, D, answer= line.strip().split(",") #Remove spaces and split the line by commas
        questions.append({"question": question, "options": {"A": A, "B": B, "C": C,"D": D}, "answer": answer})
    return questions

def load_midquestions(): #create function for getting the medium level questions
    questions = []
    fileReader = open("QuestionsMid.txt", "r") #Open and read Questionsmid
    lines = fileReader.readlines() #read all lines in QuestionsMid
    for line in lines[0:]: #Iterate over the lines after the first line
        question, A, B, C, D, answer= line.strip().split(",") #Remove spaces and split the line by commas
        questions.append({"question": question, "options": {"A": A, "B": B, "C": C,"D": D}, "answer": answer})
    return questions 

def load_hardquestions(): #function for getting the hard questions
    questions = []
    fileReader = open("QuestionsHard.txt", "r") #Open and read QuestioonsHard
    lines = fileReader.readlines() #read all lines in QuestionsHard
    for line in lines[0:]: #Iterate over the lines after the first line
        question, A, B, C, D, answer= line.strip().split(",") #Remove spaces and split the line by commas
        questions.append({"question": question, "options": {"A": A, "B": B, "C": C,"D": D}, "answer": answer})
    return questions
