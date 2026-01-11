from openai import OpenAI

client = OpenAI(
    api_key="sk-proj-WxS17ehGk2PnwmzCHCDWT3B1bkFJFMj6bYTK9jG1bqZaFTcj"
)

# completion = client.chat.completions.create(
# model="gpt-3.5-turbo",
# messages=[
# {"role": "system", "content": "You are a virtual assistant named Jarvis, skilled in general tasks like Alexa and Google Cloud."},
# {"role": "user", "content": "What is coding"}
# ]
# )
# print (completion.choices[0].message)
response = client.responses.create(
    # model: "gpt-5-nano",
    model= "gpt-5-nano",
    
    input= "Write a one-sentence bedtime story about a unicorn."
)

print(response.output_text)