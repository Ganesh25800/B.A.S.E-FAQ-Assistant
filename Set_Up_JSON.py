import json
import os

def LoadDataIntoJson():
    print()

def AddingUser(name,userid,password,interest):
    if os.path.exists("users.json"):
        with open("users.json","r") as f:
            data = json.load(f)
    else:
        data = {"users":[]}

    newUser = {
        "name" : name,
        "userid" : userid,
        "password" : password,
        "interest" : interest
    }

    data["users"].append(newUser)   

    with open("users.json", "w") as f:
        json.dump(data, f, indent=4)

    return True      