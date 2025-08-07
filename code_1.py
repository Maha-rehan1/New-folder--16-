import random 
class fruitquiz:
    def __init__(self):
        self.fruits = {"apple":"red" , "mango" : "yellow", "watermelon" : "green" , "banana" : "yellow", "blueberry" : "blue"}
    def quiz(self):
        while True:
            fruit,color = random.choice(list(self.fruits.items()))
            print("what is the color of ",fruit)
            ans = input()
            if ans.lower() == color:
                print("the ans is correct!!")
            else:
                print("the ans is incorrect :(")
            restart = input("Would you like to play again (yes/no)")
            if restart == 'no':
                break
obj = fruitquiz()
print("Welcome to the FruitQuiz!!")
obj.quiz()
