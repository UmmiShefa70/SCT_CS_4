from datetime import datetime

log_file = "keystroke_log.txt"

print("Safe Keystroke Logger")
print("Type text and press Enter.")
print("Type 'exit' to stop.\n")

while True:
    text = input("Input: ")

    if text.lower() == "exit":
        print("Logging stopped.")
        break

    with open(log_file, "a") as file:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"[{timestamp}] {text}\n")

print(f"Data saved to '{log_file}'")