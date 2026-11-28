import inputChoice
import loginLib
from loginLib import userCredential as uc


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


def inputUserCredential():
    username = input("Insert username: ")
    password = input("Insert password: ")
    return (username, password)


def main():
    print("Program starting.")
    uc.readCredentials()
    while True:
        if uc.currentUser < 0:
            showMainOptions()
            choice = inputChoice.process_input(min=0, max=2)
            if choice == 1:
                userInfo = inputUserCredential()
                loginLib.login(userInfo[0], userInfo[1])
                if uc.currentUser > 0:
                    print("Authentication successful!")
                else:
                    print("Authentication failed!")
            elif choice == 2:
                userInfo = inputUserCredential()
                loginLib.register(userInfo[0], userInfo[1])
                uc.writeCredentials()
                print("User registration completed!")
            elif choice != 0:
                print("Unknown option.")
            else:
                print("Exiting program.\n")
                break
        else:
            showUserMenu()
            choice = inputChoice.process_input(min=0, max=2)
            if choice == 1:
                print("Profile ID {ID} - {username}".format(
                    ID=uc.cList[uc.currentUser].ID,
                    username=uc.cList[uc.currentUser].username))
            elif choice == 2:
                loginLib.change_password(
                    username=uc.cList[uc.currentUser].username,
                    password=input("Insert new password: "))
                uc.writeCredentials()
                print("Password changed successfully!")
            elif choice != 0:
                print("Unknown option.")
            else:
                uc.currentUser = -1
                print("Logging out...")
        print()
    print("Program ending.")
    return None


if __name__ == "__main__":
    main()
