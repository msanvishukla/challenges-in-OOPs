import random
class fruit_quiz:
    def __init__(self):
        self.fruits = {"apple":"red","banana":"yellow","plum":"purple","kiwi":"brown","pear":"green"}
    def quiz(self):
        while True:
            fruit,colour = random.choice(list(self.fruits.items()))
            print("What is the colour of ",fruit)
            user_answer = input()
            if user_answer.lower()  == colour:
                print("Correct answer 😃😃😃")
            else :
                print("Wrong answer 😔😔😔😔😔😔😔😔")
            option = int(input("Enter 0 if you want to play again "))
            if option :
                break
print("Welcome to Fruit quiz")
o = fruit_quiz()
o.quiz()