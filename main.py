import random
password = []
letters = random.randint(8,18)
#random password--------------------------------------------------------
for i in range(letters):
    num = random.randint(64,122)
    password.append(chr(num))
for j in range(20-letters):
    numbers = random.randint(1,9)
    password.append(numbers)

random.shuffle(password)
password = "".join(map(str,password))
#---------------------------------------------------------------------
escape = True
while escape:
    a = 0
    trys = 5
    print("---------Bank account---------")
    mail = input("Enter your email: ")
    mail_password = input("Enter your email password: ")
    print(password)
    randompass = input("Would you like to use a randomly geanarated pass word(Y/N):")
    if randompass.lower() == "y":
        Bank_Password = password
    elif randompass.lower() == "n":
        Bank_Password = input("Please enter a password: ")
    else:
        print("Invaled")
        continue
    print("\n","\n")
    if randompass.lower() == "y":
        print("---------You have oppened your bank account---------")
    else:
        Bank_Password2 = input("Please enter your bank password: ")
        if Bank_Password == Bank_Password2:
            print("---------You have oppened your bank account---------")
        else:
            for i in range(trys):
                Bank_Password2 = input("Please enter your bank password: ")
                if Bank_Password == Bank_Password2:
                    print("---------You have oppened your bank account---------")
                    break
                else:
                    trys-=1
                    print("You have",trys,"left")
                    continue

    end_= input("end?(Y/n): ")
    if end_.lower() == "y":
        escape = False
    else:
        escape = True