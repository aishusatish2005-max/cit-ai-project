


# #AI CHATBOT

# while True:
#     user = input("You: ")
#     if user.lower() == "bye":
#         print("Bot: Goodbye! Have a great day")
#         break
#     print("Bot: You said:", user)



# #RULE-BASED CHATBOT

# responses ={
#     "hello":"Hi ! How can I help you?",
#     "goodmorning":"Good morning! How are you?",
#     "hi":"Hello!",
#     "how are you":"I'm doing great!",
#     "what is ai":"AI stands for Artificial Intelligence.",
#     "python":"Python is one of the most popular programming languages.",
#     "bye":"Goodbye!"  
# } 
# while True:
#     user = input("You: ").lower()
#     if user == "bye":
#         print("Bot: responses['bye']")
#         break
#     print("Bot:", responses.get(user, "Sorry, I don't understand that."))


# #checking API response
# import requests
# url = "https://catfact.ninja/fact"
# response = requests.get(url)
# print(response.json())

# import requests
# url = "https://official-joke-api.appspot.com/random_joke"
# response = requests.get(url)
# print(response.json())


# #checking the response when github api is called

# import requests
# username = input("Enter a GitHub username: ")
# url = f"
# response = requests.get(url)
# print(response.json())

# #Convert python to json data
# import json

# student_data = {
#     "name": "Alice",
#     "age": 22,
#     "major": "Computer Science",
#     "courses": ["Data Structures", "Algorithms", "Machine Learning"]
# }
# json_data = json.dumps(student_data, indent=4)
# print(json_data)

# #Convert json data to python 
# import json

# json_data = '{"name": "Alice", "age": 22, "major": "Computer Science", "courses": ["Data Structures", "Algorithms", "Machine Learning"]}'
# python_dict = json.loads(json_data)
# print(python_dict)

# import json
# text = '{"name": "Aishu", "age": 21, "city": "davnegere"}'
# obj = json.loads(text)
# print(obj["name"])
# print(obj["age"])
# print(obj["city"])

# import requests
# url = "https://api.agify.io?name=bob"
# response = requests.get(url)
# print(response.json())

# print("Name:", response.json()["name"])
# print("Age:", response.json()["age"])

# #checking API post method 
# import requests
# url = "https://jsonplaceholder.typicode.com/posts"
# data = {
#     "title": "machine learning",
#     "body": "i learned machine learning",
#     "userId": 1
# }
# response = requests.post(url, json=data)
# print(response.status_code)
# print(response.json())

# import requests
# url = "https://jsonplaceholder.typicode.com/posts"
# data = {
#     "name": "aishu",
#     "age": 21,
#     "city": "davangere"
# }
# response = requests.post(url, json=data)
# print(response.status_code)
# print(response.json())
