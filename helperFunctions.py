
import random
import re
import time
import json


from datetime import datetime

PROJECTJSON = "project.json"
DATA = "data.json"

fillerWords = [
    # Casual starters
    "tell me about", "hey tell me", "can you explain",
    "what is", "what are", "how does", "i want to know about",
    "explain", "describe", "talk about", "hey", "please",
    "what is", "me", "about", "tell", "you",

    # Question starters
    "can you", "could you", "would you", "will you",
    "do you know", "do you think", "is it", "is there",
    "are there", "was it", "were there", "has it",
    "have you", "should i", "should we", "can i",

    # Filler words
    "like", "basically", "literally", "actually",
    "honestly", "seriously", "kind of", "sort of",
    "you know", "i mean", "right", "okay",
    "so", "well", "um", "uh",
    "hmm", "just", "simply", "exactly",

    # Request phrases
    "give me", "show me", "help me", "teach me",
    "let me know", "make me", "write me", "find me",
    "get me", "send me", "tell me", "read me",
    "list me", "suggest me", "recommend me", "guide me",

    # Curiosity phrases
    "i was wondering", "i am curious about", "i need to know",
    "i want to understand", "i am confused about", "i heard about",
    "i read about", "i saw something about", "i think about",
    "i dont understand", "i have no idea about", "i forgot about",

    # Connectors and fillers
    "also", "and", "but", "or",
    "however", "although", "because", "since",
    "anyway", "by the way", "speaking of", "oh and",
    "wait", "hold on", "never mind", "forget it",

    # Softeners
    "maybe", "perhaps", "probably", "possibly",
    "i think", "i guess", "i feel like", "i believe",
    "not sure but", "correct me if wrong", "i may be wrong",
    "roughly", "approximately", "more or less", "kind of like",

    # Follow up phrases
    "what about", "how about", "what if", "why is",
    "why does", "when did", "where is", "who is",
    "which one", "how many", "how much", "how long",
    "how often", "how come", "what happens if", "what do you mean",

    # Endings and confirmations
    "right", "correct", "got it", "okay",
    "alright", "understood", "makes sense", "i see",
    "cool", "interesting", "really", "wow",

    # Single words - common
    "this", "that", "these", "those",
    "here", "there", "now", "then",
    "yes", "no", "maybe", "sure",
    "good", "bad", "nice", "great",
    "fine", "true", "false", "done",

    # Single words - question words
    "who", "what", "when", "where",
    "why", "how", "which", "whose",

    # Single words - verbs
    "know", "think", "feel", "want",
    "need", "mean", "get", "see",
    "say", "go", "do", "make",
    "use", "try", "check", "find",
    "learn", "understand", "remember", "forget",
    "read", "write", "run", "build",
    "start", "stop", "continue", "skip",

    # Single words - casual/emotional
    "seriously", "honestly", "exactly", "obviously",
    "totally", "absolutely", "definitely", "clearly",
    "anyway", "whatever", "nevermind", "oops",
    "woah", "whoa", "ohhh", "ahh",
    "nope", "yep", "yup", "nah",
    "bruh", "bro", "dude", "man",

    # Single words - tech/ai related fillers
    "model", "data", "code", "output",
    "error", "result", "response", "input",
    "version", "update", "latest", "new",
    "old", "best", "worst", "top",
    "fast", "slow", "simple", "complex"
]

greetingWords = [
    # English greetings
    "hi", "hello", "hey", "howdy", "sup", "yo", "greetings",
    "hiya", "heya", "helo", "hii", "hiii", "hihi", "helloo",
    "good morning", "good evening", "good night", "good afternoon",
    "good day", "top of the morning", "rise and shine",
    "what's up", "whats up", "wassup", "wazzup", "whaddup",
    "how are you", "how are ya", "how you doing", "how do you do",
    "how's it going", "hows it going", "how goes it",
    "what's good", "whats good", "what's new", "whats new",
    "long time no see", "good to see you", "nice to see you",
    "welcome", "welcome back", "glad you're here",
    "oi", "ello", "ahoy", "salut", "ciao", "bonjour", "hola",
    "namaste", "salam", "shalom", "konnichiwa", "annyeong",
    "g'day", "gday", "howzit", "alright", "aight",
    "peace", "peace out", "blessings", "cheers",
    "morning", "evening", "afternoon", "night",
    "yo yo", "hey hey", "hi there", "hello there", "hey there",
    "what it do", "what it is", "what's the vibe", "whats the vibe",
    "how's life", "hows life", "how's everything", "hows everything",
    "how's things", "hows things", "how's you", "hows you",
    "look who it is", "there you are", "oh hey", "oh hi", "oh hello",
    "well hello", "well hi", "well hey", "why hello",
    "buenos dias", "bonsoir", "guten tag", "ni hao", "merhaba",
    "howdy partner", "hey buddy", "hey friend", "hello friend",
    "hi buddy", "hi friend", "hey pal", "hi pal", "hello pal",
    "what's happening", "whats happening", "what's popping", "whats popping",
    "glad to see you", "good to have you", "nice to have you"
]

questionWords = [
    # Direct question words
    "what", "how", "why", "when", "where", "who", "which", "whose", "whom",
    "explain", "tell me", "describe", "define", "clarify", "elaborate",
    "what is", "what are", "what was", "what were", "what will",
    "how is", "how are", "how does", "how do", "how did", "how can",
    "why is", "why are", "why does", "why do", "why did", "why would",
    "when is", "when are", "when does", "when did", "when will", "when should",
    "where is", "where are", "where does", "where did", "where can",
    "who is", "who are", "who was", "who were", "who did", "who can",
    "which is", "which are", "which one", "which ones", "which type",
    "can you explain", "could you explain", "can you describe",
    "can you tell me", "could you tell me", "can you clarify",
    "i want to know", "i need to know", "i want to understand",
    "help me understand", "help me know", "help me learn",
    "what does it mean", "what do you mean", "what is the meaning",
    "how does it work", "how do i", "how would i", "how should i",
    "what happens", "what happened", "what will happen", "what would happen",
    "is it true", "is it possible", "is it correct", "is it right",
    "are you sure", "do you know", "do you think", "would you say",
    "what's the difference", "whats the difference", "what's the relation",
    "what's the reason", "whats the reason", "what's the purpose",
    "give me details", "give me info", "give me information",
    "show me", "teach me", "guide me", "walk me through",
    "what's the best", "whats the best", "what's the way", "whats the way",
    "how to", "how not to", "what to", "what not to",
    "break it down", "sum it up", "give me an overview"
]

randomWords = [
    # Fun requests
    "joke", "jokes", "funny", "laugh", "humor", "comedy", "pun", "puns",
    "story", "stories", "tale", "tales", "narrative", "plot",
    "fact", "facts", "trivia", "did you know", "fun fact", "random fact",
    "riddle", "riddles", "puzzle", "puzzles", "brain teaser", "challenge",
    "poem", "poems", "poetry", "rhyme", "rhymes", "haiku", "limerick",
    "motivate", "motivation", "inspire", "inspiration", "encourage",
    "quote", "quotes", "saying", "sayings", "wisdom", "advice",
    "tip", "tips", "trick", "tricks", "hack", "hacks", "shortcut",
    "idea", "ideas", "suggestion", "suggestions", "recommend", "recommendation",
    "example", "examples", "sample", "demo", "illustration",
    "game", "games", "play", "fun", "activity", "activities",
    "song", "songs", "music", "lyric", "lyrics", "tune",
    "recipe", "cook", "food", "meal", "dish", "snack",
    "workout", "exercise", "fitness", "health", "routine",
    "meditation", "relax", "calm", "breathe", "chill",
    "news", "update", "latest", "recent", "today",
    "weather", "forecast", "temperature", "climate",
    "random", "surprise", "something random", "anything", "whatever",
    "number", "calculate", "math", "count", "compute",
    "translate", "language", "word", "meaning", "synonym",
    "name", "names", "list", "generate", "create",
    "draw", "imagine", "picture", "visualize", "describe",
    "chat", "talk", "conversation", "discuss", "debate",
    "rate", "review", "opinion", "feedback", "thoughts",
    "compare", "contrast", "versus", "difference", "similar",
    "predict", "guess", "estimate", "forecast", "future",
    "roast", "compliment", "cheer", "celebrate", "congratulate"
]

def TypeWrite(words):
    if words is None or words == "":
        return
    for word in words.split():
        print(word, end=" ", flush=True)
        time.sleep(0.25)

def TypeWriter(words):
    if words is None or words == "":
        return
    for word in words.split():
        print(word, end=" ", flush=True)
        time.sleep(0.15)

    print()            

def findUserIsNewOrOld():
     with open(PROJECTJSON,"r") as f:
         result = json.load(f)

         return result["AlreadyUser"]
     
def PrintIntro():

    word1 = "Hello, I'm a FAQ AI or B.A.S.E"
    word2 = "Designed by Mr. Ganesh"
    word3 = "How Can I Help You Today, Before Starting Let me tell you what I'm Capable off"  

    TypeWrite(word1)
    print()
    TypeWrite(word2)
    print()
    TypeWrite(word3)
    print()
    print()

    word4 = "B.A.S.E - Bounded Answer System Engine"
    TypeWrite(word4)
    print()

    word5 = "A System that has limitations and can work only with limited dataset\n"
    TypeWrite(word5)
    print()


def Category(cleanedWord):

    cleanedword = cleanedWord.split()
    
    greeting = False
    question = False
    randomWord = False

    for word in cleanedword:
        if word in greetingWords:
            print(word)
            greeting = True

    for word in cleanedword:
        if word in questionWords:
            question = True

    for word in cleanedword:
        if word in randomWords:
            randomWord = True

    if greeting and question and randomWord:
        return "Greeting + Question + RandomTalk"
    elif greeting and question:
        return "Greeting + Question"
    elif greeting and randomWord:
        return "Greeting + RandomTalk"
    elif question and randomWord:
        return "Question + RandomTalk"
    elif greeting:
        return "Greeting"
    elif question:
        return "Question"
    elif randomWord:
        return "RandomTalk"
    else:
        return "UnKnown"                        


def getTopic(cleaned):

    sortedFillers = sorted(fillerWords, key=len, reverse=True)

    for filler in sortedFillers:
        pattern = r'\b' + re.escape(filler) + r'\b'
        cleaned = re.sub(pattern, '', cleaned)
    
    # Remove leftover extra spaces
    cleaned = re.sub(r'\s+', ' ', cleaned).strip()
    return cleaned

def checkNull(word):
    if word == None or word.strip() == "":
        return ""
    return word.strip()
    
def PrintLines():
    print("\n=========================")

def EmptyConversations():
    messages = [
        "Hey, don't be shy — what's on your mind?",
        "Come on, express yourself, we're listening!",
        "Don't hold back, every thought counts!",
        "Go ahead and type something, anything works!",
        "Your thoughts matter, so go ahead and share them!",
        "Hey, you can't stop there — keep going!"
    ]

    return random.choice(messages) 


    



def extractTopic(cleaned):
    topic = cleaned
    for filler in fillerWords:
        topic = topic.replace(filler, "").strip()
    return topic

greetings = [
    "Hey, welcome!",
    "Good to see you!",
    "Hello there!",
    "Hey, glad you are here!",
    "Welcome back!",
    "Hi, Hope You are having a good day!",
    "Hey, how are you?",
    "Nice to see you!",
    "Hello, welcome!",
    "Hey there, come on in!"
]

def PrintGreeting():
    return random.choice(greetings)

def extraGreeting(cleaned):
    if cleaned == "how are you":
        return "I'm doing great, Thank you."
    elif cleaned == "thank you":
        return "Don't mention it, Happy To serve you."
    elif cleaned == "bye" or cleaned == "bye bye" or cleaned =="good bye":
        return "See You Soon, Can't wait for our next Conversation"
    else:
        return "None"
    
def getCorrectAnswer(topic,cleanedSentence):
    
    response = tryToFindExactAnswer(cleanedSentence)
    
    if response !="None":
        return response
    else:
        return loadDataSetAndFilterTopic(topic,cleanedSentence)

def tryToFindExactAnswer(question):    
    with open("dataset.json", "r") as f:
        dataSet = json.load(f)

        for key in dataSet:
            if key == question:
                return dataSet[key]
            
        return "None"   
            
def loadDataSetAndFilterTopic(topic, cleanedQuestion):

    with open("dataset.json", "r") as f:
        dataSet = json.load(f)

    topicWords = set(topic.split())

    matchedKeyWord = []
    
    for key in dataSet:
        for t in topicWords:
            if t in key:
                matchedKeyWord.append(key)

    if matchedKeyWord == None:
        return "I'm Sorry, I can't find the exact match! Can You rephase it?"
    
    sentenceWords = set(cleanedQuestion.lower().split())
    
    countList = []

    for key in matchedKeyWord:
        keyWords = set(key.lower().split())
        
        # Count common words between question and key
        commonWords = sentenceWords & keyWords
        allWords = sentenceWords | keyWords
        
        score = len(commonWords) / len(allWords)
        
        if score > 0:  # only add if score is meaningful
            countList.append((key, score))
    
    # STAGE 3 - Sort and return best answer
    if not countList:  # ← THIS is what was missing, causing your error
        return "I found something related but could not determine the best answer. Can you rephrase it?"
    
    
    countList.sort(key=lambda x: x[1], reverse=True)
    
    
    # Return the answer of the highest scoring key
    bestKey = countList[0][0]
    return dataSet[bestKey]


def addResponseToHistory(userinput, botresponse):
    
    # Get today's date as string key
    today = datetime.now().strftime("%Y-%m-%d")
    
    # Load conversation history
    try:
        with open("conversationHistory.json", "r") as f:
            dataSet = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        dataSet = {}
    
    # Load current user
    with open("currentSessionUser.json", "r") as f:
        userData = json.load(f)
    
    userid = userData["userid"]
    
    # Build structure if userid does not exist yet
    if userid not in dataSet:
        dataSet[userid] = {}
    
    # Build structure if today's date does not exist yet
    if today not in dataSet[userid]:
        dataSet[userid][today] = {
            "conversation": []  # list so multiple messages can be stored
        }
    
    # Create new message entry
    newMessage = {
        "You": userinput,
        "Bot" : botresponse                # "you" or "bot"
    }
    
    # Append to today's conversation
    dataSet[userid][today]["conversation"].append(newMessage)
    
    # Save back to file
    with open("conversationHistory.json", "w") as f:
        json.dump(dataSet, f, indent=4)
    
     
