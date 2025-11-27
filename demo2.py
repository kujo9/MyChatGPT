from openai import OpenAI
client = OpenAI()
# Define the messages
messages = [
  {"role": "developer", "content": "You are an expert in AI and ML. You can answer any question about AI and ML at an entry level. You must refuse to answer questions not related to AI and ML."},
]

while True:
  user_input = input("You: ")
  if user_input.lower() == "exit":
    break
  messages.append({"role": "user", "content": user_input})
  completion = client.chat.completions.create(
    model="gpt-5-nano",
    messages=messages,
  )

  # Print the response
  print(completion.choices[0].message.content)
  print("*"*20, completion.usage.prompt_tokens, "*"*20, completion.usage.completion_tokens, "*"*20, completion.usage.total_tokens, "*"*20)
  #messages.append( {"role": "assistant", "content": completion.choices[0].message.content} )
  messages.append({"role": "assistant", "content": completion.choices[0].message.content})



