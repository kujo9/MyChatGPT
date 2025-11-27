from openai import OpenAI
client = OpenAI()

completion = client.chat.completions.create(
    model="gpt-5-nano",
    messages=[
        {
         "role": "user", 
         "content": "Explain first key capability of AI?"
         }
    ]
)

print(completion.choices[0].message.content)