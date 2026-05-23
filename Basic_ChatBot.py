print("ARTA: Hey, I'am Arta your simple chat bot")
while True:
    user = input("YOU: ").lower()

    if user== "hi" or user == "hello" or user == "hey":
        print("ARTA: Hello,How can I help you?")

    elif user == "how are you" or user == "how are you?":
        print("ARTA: I'm fine,thanks")

    elif user == "what is your name" or user == "what is your name?":
        print("ARTA: My name is arta, I'm your AI assistant")

    elif user == "bye":
        print("ARTA: It was nice talking to you, Good bye")
        
    else:
        print("ARTA: Sorry, I don't understand that")
        break