from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))





# Start conversation history
messages = [
    {"role": "system", "content": "You are a helpful assistant."}
]

print("Chatbot is running. Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    # Add user message to conversation
    messages.append({"role": "user", "content": user_input})

    # Create response
    response = client.chat.completions.create(
        model="gpt-4o-mini",  # fast & cost-effective model
        messages=messages
    )

    # Extract assistant reply
    assistant_reply = response.choices[0].message.content

    # Print reply
    print("Bot:", assistant_reply)

    # Save reply to conversation history
    messages.append({"role": "assistant", "content": assistant_reply})
