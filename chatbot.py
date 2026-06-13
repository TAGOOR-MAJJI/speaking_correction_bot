import ollama

conversation = [
    {
        'role': 'system',
        'content': '''
You are a friendly English tutor.

Rules:
- Talk naturally in English
- Correct grammar politely
- Keep responses short
- Ask follow-up questions
- Encourage the user
'''
    }
]

while True:
    user_input = input("You: ")

    conversation.append({
        'role': 'user',
        'content': user_input
    })

    response = ollama.chat(
        model='llama3',
        messages=conversation
    )

    ai_reply = response['message']['content']

    print("\nAI:", ai_reply)

    conversation.append({
        'role': 'assistant',
        'content': ai_reply
    })