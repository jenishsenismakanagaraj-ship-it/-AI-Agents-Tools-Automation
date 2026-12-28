memory = []

def study_tips():
    print("Study daily and revise regularly!")

def answer_question():
    question = input("Enter your question: ")
    memory.append(question)
    print("Question saved:", question)

def view_memory():
    print("\nPrevious Questions:")
    for q in memory:
        print("-", q)


def calculator_tool():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print("Addition:", a + b)
    print("Subtraction:", a - b)
    print("Multiplication:", a * b)
    if b != 0:
        print("Division:", a / b)
    else:
        print("Division not possible.")

while True:
    print("\n===== AI STUDENT ASSISTANT =====")
    print("1. Ask a Question")
    print("2. Get Study Tips")
    print("3. View Memory")
    print("4. Calculator Tool")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        answer_question()
    elif choice == "2":
        study_tips()
    elif choice == "3":
        view_memory()
    elif choice == "4":
        calculator_tool()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice")
