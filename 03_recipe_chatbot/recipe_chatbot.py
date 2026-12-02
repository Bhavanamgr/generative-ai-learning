
import ollama

messages = [
    {
        "role": "system",
        "content": "You are a friendly cooking assistant. Suggest easy recipes, explain cooking steps, and answer food-related questions in simple English."
    }
]

model_name = "llama3.2:latest"

while True:
    user_prompt = input("You: ")

    if user_prompt.lower() == "bye":
        print("Assistant: Happy cooking! Goodbye!")
        break

    user_role = {
        "role": "user",
        "content": user_prompt
    }

    messages.append(user_role)

    response = ollama.chat(
        model=model_name,
        messages=messages
    )

    response = response.message.content

    print("Recipe Assistant:", response)

    assistant_role = {
        "role": "assistant",
        "content": response
    }

    messages.append(assistant_role)
