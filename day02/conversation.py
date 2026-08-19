import storage as s
import json


def conversation():
    question = input("Please ask a question: ")
    s.storage(question)
    print("Asked successfully")


def view_conversations():
    with open("conversations.json", "r") as f:
        data = json.load(f)
        for question in data:
            print(f"{data.index(question)+1}. {question}")
