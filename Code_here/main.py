## NOT Modular

# print("Hello, What is your name?")
# name = input()
# print(f"Nice to meet you {name}")

# modular

# def greet_user():
#     name = input("Hello, Please enter your name: ")
#     print(f"Nice to meet you {name}!!!, Welcome to Data Science learning")

# greet_user()


from utils import greet


def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def main():
    print(add(2,4))
    print(subtract(6,4))

main()
print(greet("Eileen Ama Ackabah!!"))
