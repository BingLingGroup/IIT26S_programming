import os
import hashlib

import inputChoice

HERE = os.path.abspath(os.path.dirname(__file__))
CREDENTIALS = "credentials.txt"


class userCredential:
    def __init__(self,
                 ID=0,
                 username="",
                 passwordMd5=""):
        self.ID = ID
        self.username = username
        self.passwordMd5 = passwordMd5

    @classmethod
    def fromCredentialRow(cls,
                          row):
        credentialObj = cls()
        attrList = row.split(";")
        credentialObj.ID = attrList[0]
        credentialObj.username = attrList[1]
        credentialObj.passwordMd5 = attrList[2]
        return credentialObj


def readCredentials() -> list[userCredential]:
    filename = os.path.join(HERE, CREDENTIALS)
    credentialList = []
    with open(filename, encoding="utf-8", mode="r") as input_file:
        lines = input_file.readlines()
        for line in lines:
            content = line.strip()
            if content:
                credentialList.append(
                    userCredential.fromCredentialRow(content))
        return credentialList


def writeCredentials(credentialList: list[userCredential]) -> None:
    filename = os.path.join(HERE, CREDENTIALS)
    lines = ""
    for credential in credentialList:
        line = "{ID};{name};{md5}\n".format(ID=credential.ID, 
                                          name=credential.username, 
                                          md5=credential.passwordMd5)
        lines = lines + line
    with open(filename, encoding="utf-8", mode="w") as output_file:
        output_file.write(lines)
    return None


def showMainOptions() -> None:
    print("""Options:
1 - Login
2 - Register
0 - Exit""")
    return None


def showUserMenu() -> None:
    print("""User menu:
1 - View profile
2 - Change password
0 - Logout""")
    return None


def authenticateUser(credentialList,
                     newCredential):
    userIndex = -1
    i = 0
    for userInfo in credentialList:
        if userInfo.username == newCredential.username:
            if userInfo.passwordMd5 == newCredential.passwordMd5:
                userIndex = i
        i = i + 1
    return userIndex


def inputUserCredential():
    newCredential = userCredential()
    newCredential.username = input("Insert username: ")
    md5 = hashlib.md5()
    md5.update(input("Insert password: ").encode("utf-8"))
    newCredential.passwordMd5 = md5.hexdigest()
    return newCredential


def main():
    print("Program starting.")
    credentialList = readCredentials()
    userIndex = -1
    while True:
        if userIndex < 0:
            showMainOptions()
            choice = inputChoice.process_input(min=0, max=2)
            if choice == 1:
                userIndex = authenticateUser(credentialList=credentialList,
                                             newCredential=inputUserCredential())
                if userIndex > 0:
                    print("Authentication successful!")
                else:
                    print("Authentication failed!")
            elif choice == 2:
                newCredential = inputUserCredential()
                newCredential.ID = len(credentialList)
                credentialList.append(newCredential)
                writeCredentials(credentialList)
                print("User registration completed!")
            else:
                print("Exiting program.\n")
                break
        else:
            showUserMenu()
            choice = inputChoice.process_input(min=0, max=2)
            if choice == 1:
                print("Profile ID {ID} - {username}".format(
                    ID=credentialList[userIndex].ID,
                    username=credentialList[userIndex].username))
            elif choice == 2:
                pass
            else:
                userIndex = -1
                print("Logging out...")
        print()
    print("Program ending.")
    return None


if __name__ == "__main__":
    main()
