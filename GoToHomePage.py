from datetime import datetime
import json
import re
import helperFunctions as hf

userInterest = ""


def WelcomeMessage():

    with open("currentSessionUser.json", "r") as f:
        data = json.load(f)

        userid = data["userid"]
        name = data["name"]

        global userInterest
        userInterest = data["interest"]

    userData = None

    try:
        with open("conversationHistory.json", "r") as f:
            userChat = json.load(f)
            
            if userid in userChat:
                userData = userChat[userid]
    except (FileNotFoundError, json.JSONDecodeError, KeyError):
        userData = None

    if userData is not None:
        print()
        word = "\n\nWelcome Back, " + name + " :)"
        hf.TypeWrite(word)
        print()
        choice = input("New Conversation (Y) / Load Old Conversation (N) : ")

        if choice == "Y" or choice == "y":
            newConversation()
        elif choice == "N" or choice == "n":
            loadOldConversation()
        else:
            hf.TypeWrite("Invalid choice, Starting New Conversation...")
            print()
            newConversation()
    else:
        print()
        word1 = "\n\nHello, " + name
        hf.TypeWrite(word1)
        print()
        word2 = "Welcome To Your First Conversation"
        hf.TypeWrite(word2)
        print()
        word3 = "I'm So Excited For Our First Conversation, So What Shall We Discuss Today :)"
        hf.TypeWrite(word3)
        print()
        word4 = "Before we begin! If you want to Quit, just type Quit!"
        hf.TypeWrite(word4)
        print()
        print()
        word5 = "Let's Get Started"
        hf.TypeWrite(word5)
        print()
        newConversation()


def loadOldConversation():

    print()
    print("==============================================================================")
    print()

    
    try:
        with open("conversationHistory.json", "r") as f:
            dataSet = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        dataSet = {}

    
    try:
        with open("currentSessionUser.json", "r") as f:
            currentUser = json.load(f)
        userid = currentUser["userid"]
    except (FileNotFoundError, json.JSONDecodeError, KeyError):
        userid = None

    
    if not dataSet or userid is None or userid not in dataSet:
        hf.TypeWrite("I've Seen You Have No Old Conversation")
        print()
        hf.TypeWrite("Let's Start a New One, Hang On. . . Here We Go")
        print()
        newConversation()
        return

    data = dataSet[userid]

    
    if not data:
        hf.TypeWrite("I've Seen You Have No Old Conversation")
        print()
        hf.TypeWrite("Let's Start a New One, Hang On. . . Here We Go")
        print()
        newConversation()
        return

    
    for date in data:
        print()
        print(f"  Date : {date}")
        print("-------------------------------")
        print()

        conversations = data[date]["conversation"]

        for message in conversations:
            userMsg = message["You"]
            botMsg  = message["Bot"]

            hf.TypeWriter("You : " + userMsg)
            hf.TypeWriter("Bot : " + botMsg)
            
            
            print()

    print("==============================================================================")
    print()
    hf.TypeWrite("That Was Your Old Conversation! Let's Continue . . .")
    print()
    newConversation()


def newConversation():

    print()
    print("==============================================================================")
    print()

    while True:
        print()

        userInput = input("You : ")

        inputIsEmpty = hf.checkNull(userInput)

        if inputIsEmpty == "":
            print()
            res = hf.EmptyConversations()
            hf.TypeWrite(res)
            print()
            continue

        elif inputIsEmpty == "Quit" or inputIsEmpty == "quit":
            word = "Sure, Happy To Assist You Today, Hope You Gonna Come Back Soon. . . :)"
            hf.addResponseToHistory(userInput, word)
            print()
            hf.TypeWrite(word)
            print()
            return

        else:
            print()
            response = getResponse(userInput)

            if response != "":
                print("Bot : ", end="")
                hf.addResponseToHistory(userInput, response)
                hf.TypeWrite(response)
                print()


def getResponse(question):

    clean = question.lower().strip()

    cleaned = cleanInput(clean)

    
    response = hf.extraGreeting(cleaned)

    if response != "None":
        return response

    
    if "time" in cleaned and "date" in cleaned:
        now = datetime.now()
        return f"Today's Date is {now.strftime('%d-%m-%Y')} and Right now time is {now.strftime('%I:%M %p')}"

    
    if "time" in cleaned:
        now = datetime.now()
        return f"Current time is {now.strftime('%I:%M %p')}"

    
    if "date" in cleaned:
        now = datetime.now()
        return f"Today's date is {now.strftime('%d-%m-%Y')}"

    
    category = hf.Category(cleaned)


    if category == "Greeting":
        return hf.PrintGreeting()

    elif category == "Question":
        topic = hf.getTopic(cleaned)
        
        return hf.getCorrectAnswer(topic, cleaned)

    elif category == "RandomTalk":
        topic = hf.getTopic(cleaned)
        
        return hf.getCorrectAnswer(topic, cleaned)

    elif category == "Greeting + Question":
        topic = hf.getTopic(cleaned)
        
        return hf.getCorrectAnswer(topic, cleaned)

    elif category == "Greeting + RandomTalk":
        return hf.PrintGreeting()

    elif category == "Question + RandomTalk":
        topic = hf.getTopic(cleaned)
        
        return hf.getCorrectAnswer(topic, cleaned)

    elif category == "Greeting + Question + RandomTalk":
        topic = hf.getTopic(cleaned)
        
        return hf.getCorrectAnswer(topic, cleaned)

    else:
        
        topic = hf.getTopic(cleaned)
        if topic:
            
            result = hf.getCorrectAnswer(topic, cleaned)
            if result:
                return result

    return "Hmm, I'm not sure about that one. Can you rephrase it?"


def cleanInput(text):

    cleaned = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    cleaned = re.sub(r'\s+', ' ', cleaned)
    return cleaned.lower().strip()