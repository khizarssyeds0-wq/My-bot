import time

def start_bot():
    print("Bot started!")
    while True:
        command = input("Enter command: ")
        if command.lower() == "stop":
            print("Bot stopping...")
            break
        else:
            print(f"Bot received command: {command}")

if __name__ == "__main__":
    start_bot()
