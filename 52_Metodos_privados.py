class BaseClass:
    def __init__(self):
        self._protected_variable = "Protected"
        self.__private_variable = "Private"

    def protected_method(self):
        print("This method is protected")

    def __private_method(self):
        print("This method is private")

    def public_method(self):
        self.__private_method()

base1 = BaseClass()
print(base1._protected_variable)
base1.protected_method()
base1.public_method()
print(base1.__private_variable)
