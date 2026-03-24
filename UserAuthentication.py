import hashlib
import os
import helperFunctions as hf
import json
import Set_Up_JSON as setup
import GoToHomePage as home

def CheckLoginForNew():
    hf.PrintLines()
    word = "Create Your Account, We Can Start Our First Conversation :)"
    hf.TypeWrite(word)
    NewUser()
    AskLogin()
            

def CheckForOldLogin():
    hf.PrintLines()
    print("1. New User\n")
    print("2. Existing User\n")
    hf.PrintLines()
    while True:
        choice = input("\nEnter Your Choice: ").strip().lower()

        userChoice = int(choice)

        if userChoice > 3 or userChoice < 1:
            print("\nInvalid Choice! Try Again")
            continue
        elif userChoice == 1:
            NewUser()
            AskLogin()
            break
        else:
            AskLogin()
            break


def NewUser():
    while True:
        name = input("\nEnter Your Name: ").strip()

        if hf.checkNull(name) == "":
            print("\nName Can't be Null! Try Again")
            continue

        userid = input("\nEnter User-ID: ").strip().lower()

        if hf.checkNull(userid) == "":
            print("\nUser-ID cant be null! Try Again")
            continue

        password = input("\nEnter Your Password: ").strip().lower()

        if hf.checkNull(password) == "":
            print("\nPassword Cant be null! Try Again")
            continue
        
        hashedPassword = hashlib.sha256(password.encode()).hexdigest()

        word = "We are Almost There. Now Let me learn more about You"
        word2 = "Please Enter In Which Part you are more intrested in which will make me help you better :)"
        word3 = "1. Programming"
        word4 = "2. Random Talk"

        hf.TypeWrite(word)
        print()
        hf.TypeWrite(word2)
        print()
        hf.TypeWrite(word3)
        print()
        hf.TypeWrite(word4)
        print()

        choice = input("\nEnter Your Choice: ")

        userChoice = int(choice)

        userInterest = ""

        if userChoice == 1:
            userInterest = "Programming"
        else:
            userInterest = "Random Talk"

        word6 = "Creating Your Profile . . ."
        hf.TypeWrite(word6)
        print()

        result = setup.AddingUser(name,userid,hashedPassword,userInterest)
        ChangeStatus()
        if result:
            word5 = "Hello," + name + " Your Profile is Successfully Created."
            word7 = "You can login to your account :)"
            hf.TypeWrite(word5)
            print()
            hf.TypeWrite(word7)
            print()
            break
  
def ChangeStatus():
    with open("project.json","r") as f:
        data = json.load(f)

        data["AlreadyUser"] = True

        with open("project.json", "w") as f:
            json.dump(data, f, indent=4)

def AskLogin():
    while True:
        hf.PrintLines()
        print("Login")
        hf.PrintLines()
        userid = input("\nEnter User Id: ")

        id = userid.lower()

        if hf.checkNull(id) == "":
            print("\nUser Id Cant be Null! Try Again!")
            continue

        password = input("\nEnter Your Password: ")

        passs = password.lower()

        if hf.checkNull(passs) == "":
            print("\nPassword Cant be Null! Try Again")
            continue

        hashedPassword = hashlib.sha256(passs.encode()).hexdigest()

        result, currentUser = checkUserExist(id,hashedPassword)

        if result:

            with open("currentSessionUser.json", "w") as f:
                json.dump(currentUser, f, indent=4)

            home.WelcomeMessage()
            break
        else:
            continue

def RemoveCurrentSessionUser():
    with open("currentSessionUser.json","w") as f:
        json.dump({}, f)
            


def checkUserExist(useruserid,hashedpassword):

    if os.path.exists("users.json"):
        with open("users.json","r") as f:
            userData = json.load(f)

            for i in userData["users"]:
                if i["userid"] == useruserid:
                    if i["password"] == hashedpassword:
                        currentUser = {
                            "name" : i["name"],
                            "userid" : i["userid"],
                            "password" : i["password"],
                            "interest" : i["interest"]
                        }

                        return True, currentUser
                    else:
                        print("\nPassword is InCorrect!")
                        return False, None

        print("\nNo User Found With This Details! Try Again\n")
        return False, None