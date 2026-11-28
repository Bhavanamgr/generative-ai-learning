import ollama

response = ollama.chat(
    model="llama3.2:latest",
    messages=[
        {
            "role": "user",
            "content": "What is Generative AI? Explain with a simple example."
        }
    ]
)

print("AI Response:")
print(response.message.content)