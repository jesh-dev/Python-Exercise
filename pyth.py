import random

while True:
    num = random.randint(1, 5)
    if num in [2, 3, 4]:
        if num == 2:
            print("Task completed successfully!")
        elif num == 3:
            print("Operation finished!")
        elif num == 4:
            print("Random task executed!")
        break
    elif num == 5:
        print("Number is 5, re-running the task...")
        continue
    elif num == 1:
        print("Can't run a single task.")
        break

# This is a simple Python script that prints a greeting message.
# if __name__ == "__main__":
#     print("This script is running directly from vscode by jesh.")