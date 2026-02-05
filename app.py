from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "Hello, World!"



# from ai import get_ai_response

# print("Chatbot initialized. Type 'exit' or 'quit' to stop.")

# while True:
#     user_input = input("You: ")
#     if user_input.lower() in ["exit", "quit"]:
#         break
    
#     response = get_ai_response(user_input)
#     print(f"Assistant: {response}")

if __name__ == "__main__":
    app.run(debug=True)