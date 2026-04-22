

class Person:

    def __init__(self, first_name,last_name ):
        self.first_name = first_name
        self.last_name = last_name

class Customer(Person):
    def __init__(self, first_name, last_name,account_number, balance=0):
        super().__init__(first_name,last_name)
        self.account_number = account_number
        self.balance = balance

    def __str__(self):
        return f"Client {self.first_name} {self.last_name} has a remaining balance of: ${self.balance}"

    def deposit(self, deposit_number):
        self.balance += deposit_number
        return f"Your new balance is: {self.balance}"

    def withdrawl(self,withdrawl_number):
        if self.balance - withdrawl_number < 0:
            print("This would make your account negative, you can not withdrawl that amount")
        else:
            self.balance -= withdrawl_number
            print(f"You have withdrawn {withdrawl_number} making your balance now: ${self.balance}")

def make_customer():
    firstName = input("What is the first name of the Customer? ")
    lastName = input("What is the last name of the customer? ")

    new_customer = input("Are you a new customer and would like to open an account with us, please answer yes or no? ")

    if new_customer.lower() == "yes":
        print(f"Great lets get started {firstName} {lastName}!")
        account_nm = input("What is your account number? ")
        client1 = Customer(firstName,lastName,account_nm)
        return client1
    else:
        print(f"Thank you for coming {firstName} {lastName}!")

def menu():
    menu_choice = 'x'
    while not menu_choice.isnumeric() or int(menu_choice) not in range(1, 5):
        print('Choose and Option: ')
        print('''
           [1] - DEPOSIT
           [2] - WITHDRAWL
           [3] - BALANCE
           [4] - END PROGRAM
           ''')
        menu_choice = input('What is your choice? ')
    return int(menu_choice)

def start_program():
    new_client = make_customer()

    starting_balance = int(input("What ammount are you starting with? "))
    print(f"Great, your starting balance is ${starting_balance}")
    new_client.balance = starting_balance
    finish_program = False

    while not finish_program:
        print(new_client)
        choice = menu()

        if choice == 1:
            deposit_amt: int = int(input("How much do you want to add to your account? "))
            new_client.deposit(deposit_amt)
        elif choice == 2:
            withdrawl_amt:int = int(input("How much are you wanting to take out of your account? "))
            new_client.withdrawl(withdrawl_amt)
        elif choice == 3:
            print(new_client)
        elif choice == 4:
            print("Thank you for using the Rose Banking System!")
            finish_program = True

start_program()