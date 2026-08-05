#very fun game! - LOL! - AWESOME!
import random
min_value = int(0)

print("This is GUESS THE NUMBER game!")
print("This game picks a random integer number for you to guess at each time you play!")
print("The min range will always be 0 when we play this! Also, 0 can be the guessing number and your max value can also be the real number!")
print("It will says your range is between, this number and that number, depending on what you choose, and both number could be the real number!\nFor example, range (7 to 9) means the real number could be 7, 8, or 9!")
print("You can choose your max value with a variety of options from easy to hard!")

while True:#infinite loop

    print("Your max value must be either 10, 100, 1000, 10000, 100000, or 1000000!\nChoose your max value below!")
    print(" ")
    user_max_input = input("What would you like your max value to be?")
    user_max_input = user_max_input.strip()
    if user_max_input.isdigit():#checks whether it is a number
            max_value = int(user_max_input)
            print("You defined your max value as \"{}\"!".format(user_max_input))#Use \ next to inverted commas when you want inverted commas to show so the computer the doesn't get confused and \ wont show

            if max_value == 10 or max_value == 100 or max_value == 1000 or max_value == 10000 or max_value == 100000 or max_value == 1000000:#different way to write while - called infinite loop
                break
    else:
        print("You defined your max value as \"{}\"!".format(user_max_input))
        print("The value you entered is not an integer!")

print("Your range is from (0 to " + str(max_value) + ")!")
print("Good luck!")

a = random.randint(min_value, max_value)

def user_input_check():
    global b
    while True:
        print(" ")
        user_input = input("Guess the number!")
        user_input = user_input.strip()
        if user_input.isdigit():#checks whether it is a number
            b = int(user_input)
            break
        else:
            print("You guessed \"{}\"!".format(user_input))
            print("The value you guessed is not an integer!\nPlease enter a number!")

user_input_check()
count = 1

while True:

    print("You guessed the number \"" + str(b) + "\"" + "!")

    if b == a:
        print("You guessed the right number!\nYou won! You are a guessing master!")

    elif b < a:
        
        min_value = max(min_value,b) 
        if(b < min_value):
            count = count -1
            print("Guess again!\nYour guess was not in the range!")

        elif b == min_value:
            min_value = min_value +1
            print("The real number is greater than the number you guessed!")

        else:
            print("The real number is greater than the number you guessed!")
        print("Your range is from ({} to {})!".format(min_value, max_value))#Different format and faster format of the same thing compared to the one below

    elif b > a:
        
        max_value = min(max_value,b) 
        if(b > max_value):
            count = count -1
            print("Guess again!\nYour guess was not in the range!\nThis did not count as one of your tries!")
        elif b == max_value:
            max_value = max_value -1
            print("The real number is smaller than the number you guessed!")
        else:
            print("The real number is smaller than the number you guessed!")
        print("Your range is from " + "(" + str(min_value) + " to " + str(max_value) + ")" + "!")

    else:
        print("I do not know!")
    
    print("You have done " + str(count) + " tries!")
    print(" ")
    if b == a:
        break
    else:
        user_input_check()
    count = count +1 

print("This is the real number that you guessed!")
print(a)

print("This is the amount of tries it took you to get the number correct!")
print(count)
print("The creator of this game is Tanush Agrawal!")
print("Thank you for playing!")
