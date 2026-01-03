from stt import listen
from commands import process_command
from tts import speak


def main():
    print("Welcome to your Voice Virtual Assistant!")
    print("Say 'exit' or 'quit' to stop the assistant.")

    while True:
        user_input = listen()
        if user_input:
            response = process_command(user_input)
            speak(response)
            if "goodbye" in response.lower():
                break


if __name__ == "__main__":
    main()
