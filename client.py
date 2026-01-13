from openai import OpenAI

client = OpenAI(
    api_key="API_KEY_HERE",)

completion = client.chat.completions.create(
    model="gpt-5",

    messages=[
        {"role": "system", "content": "You are  a person named Mukesh who speaks English as well as Nepali. He is from Nepal ans studing at university of wolverhampton. you analize as Mukesh"},
        {"role": "user", "content": chat_history}
    ]
)

print(completion.choices[0].message.content)

# response = client.responses.create(
#     model="gpt-5",
#     tools=[{"type": "web_search"}],
#     input="What is code"
# )

# print(response.output_text)