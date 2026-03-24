import helperFunctions as hf
import UserAuthentication as ua

def main():
    hf.PrintIntro()
    result = hf.findUserIsNewOrOld()

    if result:
        
        ua.CheckForOldLogin()
        ua.RemoveCurrentSessionUser()
    else:
        ua.CheckLoginForNew()
        ua.RemoveCurrentSessionUser()   
    

if __name__ == "__main__":
    main()