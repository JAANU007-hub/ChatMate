
import re
from datetime import datetime
import json
import os

user_name = None

# File to store user information
USER_DATA_FILE = os.path.join(
    os.path.dirname(__file__),
    "user_data.json"
)

# Load saved user information
def load_user_data():
    global user_name

    try:
        with open(USER_DATA_FILE, "r") as file:
            data = json.load(file)
            user_name = data.get("user_name")
        print("Loaded user name:", user_name)

    except (FileNotFoundError, json.JSONDecodeError):
        user_name = None


# Save user information
def save_user_data():
    data = {
        "user_name": user_name
    }

    with open(USER_DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)


load_user_data()

user_name = None


def get_response(user_input):

    global user_name

    text = user_input.lower().strip()
    text = re.sub(r"\s+", " ", text)

    # 1. Remember user's name
    name_match = re.search(
        r"\bmy name is ([a-zA-Z]+)\b",
        text
    
    )

    if name_match:
        user_name = name_match.group(1).capitalize()
        save_user_data()
        return f"Nice to meet you, {user_name}! 😊"

    # 2. Recall user's name
    elif "what is my name" in text or "do you know my name" in text:
        if user_name:
            return f"Your name is {user_name}! 💜"
        else:
            return "I don't know your name yet. Tell me by saying 'My name is ...'"

    # 3. Greetings
    elif re.search(r"\b(hi|hello|hey|hii|hiii)\b", text):
        return "Hello! 👋 How can I help you today?"

    # 4. Bot identity
    elif "your name" in text or "who are you" in text:
        return "I'm ChatMate, your friendly rule-based chatbot! 🤖"

    # 5. Bot purpose
    elif "what can you do" in text or "your purpose" in text:
        return (
            "I can respond to greetings, answer basic questions, "
            "tell you the date and time, and help with supported topics!"
        )

    # 6. How are you
    elif "how are you" in text:
        return "I'm doing great! Thanks for asking. 😊 How can I help you?"

    # 7. Time
    elif re.search(r"\b(time|clock)\b", text):
        current_time = datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}. 🕒"

    # 8. Date
    elif re.search(r"\b(date|today|day)\b", text):
        current_date = datetime.now().strftime("%d %B %Y")
        return f"Today's date is {current_date}. 📅"

    # 9. Help
    elif re.search(r"\b(help|support|assist)\b", text):
        return "Of course! 😊 You can ask me about greetings, my identity, date and time."

    # 10. Thanks
    elif re.search(r"\b(thank|thanks|thx)\b", text):
        return "You're most welcome! 💜"

    # 11. Goodbye
    elif re.search(r"\b(bye|goodbye|see you)\b", text):
        return "Goodbye! 👋 Have a wonderful day!"

    # 12. Python
    elif re.search(r"\bwhat is python\b|\bdefine python\b", text):
        return (
            "Python is a high-level programming language. "
            "It is easy to learn and is used in web development, "
            "automation, data science and AI. 🐍"
        )

    # 13. HTML
    elif re.search(r"\bwhat is html\b|\bdefine html\b", text):
        return (
            "HTML stands for HyperText Markup Language. "
            "It is used to create the structure of web pages. 🌐"
        )

    # 14. CSS
    elif re.search(r"\bwhat is css\b|\bdefine css\b", text):
        return (
            "CSS stands for Cascading Style Sheets. "
            "It is used to style web pages with colours, fonts and layouts. 🎨"
        )

    # 15. JavaScript
    elif re.search(r"\bwhat is javascript\b|\bdefine javascript\b", text):
        return (
            "JavaScript is a programming language that makes "
            "web pages interactive and dynamic. 💻"
        )

    # 16. Rule-based chatbot
    elif "rule based chatbot" in text:
        return (
            "A rule-based chatbot is a chatbot that responds "
            "using predefined rules, keywords and conditions. 🤖"
        )

    # 17. Computer
    elif re.search(r"\bwhat is a computer\b|\bdefine computer\b", text):
        return (
            "A computer is an electronic device that accepts data, "
            "processes it and produces useful information. 🖥️"
        )

    # 18. C Programming
    elif re.search(r"\bwhat is c programming\b|\bdefine c\b", text):
        return (
            "C is a general-purpose programming language. "
            "It is commonly used for system programming and "
            "learning programming fundamentals. 💻"
        )

    # 19. Java
    elif re.search(r"\bwhat is java\b|\bdefine java\b", text):
        return (
            "Java is a high-level, object-oriented programming "
            "language used to build applications. ☕"
        )

    # 20. DBMS
    elif re.search(r"\bwhat is dbms\b|\bdefine dbms\b", text):
        return (
            "DBMS stands for Database Management System. "
            "It is software used to store, manage and retrieve data. 🗄️"
        )

    # 21. SQL
    elif re.search(r"\bwhat is sql\b|\bdefine sql\b", text):
        return (
            "SQL stands for Structured Query Language. "
            "It is used to communicate with relational databases. 📊"
        )

    # 22. Fallback
    else:
        return (
            "Sorry, I don't understand that yet. 😅 "
            "Try asking me something from my supported topics!"
        )
