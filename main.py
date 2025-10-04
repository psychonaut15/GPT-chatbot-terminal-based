"""import openai

openai.api_key = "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"

def chat_with_gpt(prompt):
    response = openai.ChatCompletion.create(
        model="text-davinci-003",
        prompt=prompt,
        max_tokens=150
    )

    return response.choices[0].text.strip()

if __name__ == "__main__":
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit", "bye"]:
            break

        response = chat_with_gpt(user_input)
        print("Chatbot:", response)"""
"""from openai import OpenAI

client = OpenAI(api_key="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")


def chat_with_gpt(prompt):
    response = client.chat.completions.create(model="text-davinci-003",
    prompt=prompt,
    max_tokens=150)

    return response.choices[0].text.strip()

if __name__ == "__main__":
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit", "bye"]:
            break

        response = chat_with_gpt(user_input)
        print("Chatbot:", response)"""
import openai

api_key = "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"
client = openai.Client(api_key = api_key)

def chat_with_gpt(prompt):
    response = client.chat.completions.create(
        model="gpt-3.5-turbo-1106",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=150
    )

    return response['choices'][0]['message']['content'].strip()

if __name__ == "__main__":
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit", "bye"]:
            break

        response = chat_with_gpt(user_input)
        print("Chatbot:", response)


