#Objective: 
# Create a banking class that uses decorators to log activity and verify 
# security permissions, while using OOP decorators to manage data access.

def audit_log(func):#automatically write to a text file every time a sensitive action is taken
    def wrapper(*args, **kwargs):
        with open ("security_log.txt", "a") as file:
            file.write(f"A new action was performed: {func.__name__}\n")
            return func(*args, **kwargs)
    return wrapper

def verify_role(required_role):
    def decorator(func):
        def wrapper(*args, **kwargs):
            instance = args[0] # 1. Identify the 'user' object (it's usually the first arg, 'self').
            if instance.role == required_role: # 2. Check if user.role is equal to required_role.
                return func(*args, **kwargs) # 3. If yes, run the function. 
            else:
                print("Access denied.")# 4. If no, print "Access Denied".
        return wrapper
    return decorator

class SecureVault:
    def __init__(self, owner, balance, role):
        self.owner = owner
        self._balance = balance
        self.role = role

    @property
    def balance(self):
        return f"El saldo actual es: ${self._balance}"

    @verify_role("admin")
    @audit_log
    def withdraw(self, amount_with):
        if amount_with <= self._balance:
            self._balance -= amount_with
            print("Withdrawal successful")
            return f"Remaining balance: {self._balance}"
        else:
            print("Insufficcient funds")
    
    @audit_log
    def deposit(self, amount_depo):
        if amount_depo > 0:
            self._balance += amount_depo
            print("Deposit successful")
            return f"New balance: {self._balance}"
        else:
            print("Invalid deposit amount")

    @staticmethod
    def emergency_lockdown():
        print("System lockdown initiated.")
    
vault1 = SecureVault("Carlos", 1000, "admin")
print(vault1.balance)
print(vault1.withdraw(200))

vault2 = SecureVault("Sam", 2000, "employee")
print(vault2.balance)
print(vault2.withdraw(200))