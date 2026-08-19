import json


def storage(question):
    with open("conversations.json", "r") as f:
       try:
           data = json.load(f)
       except json.JSONDecodeError:
            data = []
    data.append(question)
    with open("conversations.json","w") as f:
            json.dump(data,f)