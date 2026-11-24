def check_text():
    """ This function checks whether or not the user inputs text that uses the secret word "food" or the words "dog" or "Dog" """
    while True:
        user_input = input("Give me a sentence: ")
        
        if secret_word in user_input:
            print("You used the secret word!")
            return
        elif "dog" in user_input or "Dog" in user_input:
            print('You used the word "dog" or the word "Dog"!')
            return
        else:
            print("Try again")
# return keyword is used to exit loop and function