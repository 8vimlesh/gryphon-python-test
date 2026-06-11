class AccountLockedError(Exception):
    pass
class LoginSystem:
    def __init__(self):
        self.__password = "python@123"
        self.__attempts = 3

    def login(self, password):
        if self.__attempts == 0:
            raise AccountLockedError("Account is locked!")

        if password == self.__password:
            print("Login successful!")
        else:
            self.__attempts -= 1
            print("Wrong password!")
            print("Remaining attempts:", self.__attempts)

            if self.__attempts == 0:
                raise AccountLockedError("Account is locked!")


# Create Object
user = LoginSystem()

try:
    user.login("abc")
    user.login("123")
    user.login("xyz")

except AccountLockedError as e:
    print(e)

finally:
    print("Login process ended.")