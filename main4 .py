# Advanced AI Chatbot in Python

import random
import datetime

print("===== Smart Python Chatbot =====")
print("Type 'bye' to exit.\n")

# Responses Dictionary
responses = {
    "hello": ["Hello!", "Hi there!", "Hey!"],
    "how are you": [
        "I am doing great!",
        "I'm fine, thanks!",
        "Everything is good!"
    ],
    "your name": [
        "I am SmartBot.",
        "You can call me PythonBot."
    ],
    "help": [
        "I can chat, tell time, and answer simple questions."
    ]
}

while True:
    user = input("You: ").lower()

    # Exit
    if user == "bye":
        print("Bot: Goodbye!")
        break

    # Time
    elif "time" in user:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print("Bot: Current time is", current_time)

    # Date
    elif "date" in user:
        current_date = datetime.datetime.now().strftime("%d-%m-%Y")
        print("Bot: Today's date is", current_date)

    # Calculator
    elif "calculate" in user:
        try:
            expression = user.replace("calculate", "")
            result = eval(expression)
            print("Bot: Result =", result)
        except:
            print("Bot: Invalid calculation.")

    # Random Responses
    else:
        found = False

        for key in responses:
            if key in user:
                print("Bot:", random.choice(responses[key]))
                found = True
                break

        if not found:
            print("Bot: Sorry, I don't understand that.")
