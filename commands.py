from datetime import datetime

def process_command(text):
    text = text.lower()
    if "time" in text:
        return f"The current time is {datetime.now().strftime('%H:%M')}"
    elif "your name" in text:
        return "I am your virtual assistant!"
    elif "exit" in text or "quit" in text:
        return "Goodbye!"
    else:
        return "Sorry, I didn't get that. Try asking something else."
