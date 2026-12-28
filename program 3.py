# AI STUDENT ASSISTANT AGENT

# Agent Memory
memory = []

# Tool 1: Study Tips
def study_tips():
    print("AI Agent: Study daily and revise regularly!")
    print("Practice Python programming every day.")

# Tool 2: Question Handler
def answer_question():
    question = input("Enter your question: ")
    memory.append(question)

    print("AI Agent received:", question)
    print("Your question is saved in memory.")

# Tool 3: View Memory
def view_memory():
    print("\nPrevious Questions:")
    if len(memory) == 0:
        print("No questions saved yet.")
    else:
        for q in memory:
            print("-", q)

# Main Agent
while True:
    print("\n===== AI STUDENT ASSISTANT =====")
    print("1. Ask a Question")
    print("2. Get Study Tips")
    print("3. View Memory")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        answer_question()

    elif choice == "2":
        study_tips()

    elif choice == "3":
        view_memory()

    elif choice == "4":
        print("Thank you for using AI Agent!")
        break

    else:
        print("Invalid choice!")
