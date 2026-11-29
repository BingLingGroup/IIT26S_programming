import hashlib
import os

HERE = os.path.abspath(os.path.dirname(__file__))
CREDENTIALS_FILE = os.path.join(HERE, "credentials.txt")


class userCredential:
    cList = []
    currentUser = -1

    def __init__(self,
                 ID=0,
                 username="",
                 passwordMd5=""):
        self.ID = ID
        self.username = username
        self.passwordMd5 = passwordMd5
        return None

    @classmethod
    def fromCredentialRow(cls,
                          row):
        credentialObj = cls()
        attrList = row.split(";")
        credentialObj.ID = attrList[0]
        credentialObj.username = attrList[1]
        credentialObj.passwordMd5 = attrList[2]
        return credentialObj

    @classmethod
    def readCredentials(cls):
        filename = CREDENTIALS_FILE
        if len(cls.cList) > 0:
            cls.cList.clear()
        with open(filename, encoding="utf-8", mode="r") as input_file:
            lines = input_file.readlines()
            for line in lines:
                content = line.strip()
                if content:
                    cls.cList.append(
                        cls.fromCredentialRow(content))
        return None

    @classmethod
    def writeCredentials(cls):
        filename = CREDENTIALS_FILE
        lines = ""
        for credential in cls.cList:
            line = "{ID};{name};{md5}\n".format(ID=credential.ID,
                                                name=credential.username,
                                                md5=credential.passwordMd5)
            lines = lines + line
        with open(filename, encoding="utf-8", mode="w") as output_file:
            output_file.write(lines)
        return None


def register(username: str, password: str) -> None:
    md5 = hashlib.md5()
    md5.update(password.encode("utf-8"))
    if len(userCredential.cList) == 0:
        userCredential.readCredentials()
    newCredential = userCredential(
        ID=len(userCredential.cList),
        username=username,
        passwordMd5=md5.hexdigest())
    userCredential.cList.append(newCredential)
    return None


def login(username: str, password: str) -> bool:
    i = 0
    md5 = hashlib.md5()
    md5.update(password.encode("utf-8"))
    passwordMd5 = md5.hexdigest()
    for userInfo in userCredential.cList:
        if userInfo.username == username:
            if userInfo.passwordMd5 == passwordMd5:
                userCredential.currentUser = i
                return True
        i = i + 1
    return False


def viewProfile(username: str) -> tuple:
    for userInfo in userCredential.cList:
        if userInfo.username == username:
            return (userInfo.ID, userInfo.username)
    return ()


def change_password(username: str, password: str) -> None:
    md5 = hashlib.md5()
    md5.update(password.encode("utf-8"))
    passwordMd5 = md5.hexdigest()
    for userInfo in userCredential.cList:
        if userInfo.username == username:
            userInfo.passwordMd5 = passwordMd5
    return None
