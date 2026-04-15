def game(user_input,computer):
    
    if user_input == "snake" and computer == "water":
        return "Congratulations you are winner!"
    elif user_input == "gun" and computer == "snake":
        return "Congratulations you are winner!"
    elif user_input == "water" and computer == "gun":
        return "Congratulations you are winner!"
    elif user_input == computer :
        return "Tie"
    else:
        return "You lose!"