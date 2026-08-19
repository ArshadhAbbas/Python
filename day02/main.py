import conversation
name=input("What is your name?")
choice=input("Please select your choice:\n1. Ask a question\n2. View previous questions\n")
print(name)
print("=======================================================")
if choice=="1":
    conversation.conversation()
elif choice=="2":
    conversation.view_conversations()