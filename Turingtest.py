def turing_test():
    print("Chatbot: Hello! Ask me something.")

    while True:
        user = input("You: ")

        if user.lower() == "hello":
            print("Chatbot: Hi! How are you?")
        elif user.lower() == "how are you":
            print("Chatbot: I am fine.")
        elif user.lower() == "bye":
            print("Chatbot: Goodbye!")
            break
        else:
            print("Chatbot: I don't understand.")

turing_test()