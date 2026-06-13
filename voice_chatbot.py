import speech_recognition as sr
import pyttsx3
import ollama

# Speech Recognition
recognizer = sr.Recognizer()

# Text-to-Speech
engine = pyttsx3.init()

# Conversation Memory
conversation = [
    {
        'role': 'system',
        'content': '''
You are a friendly English speaking tutor.

Rules:
- Speak naturally
- Correct grammar mistakes politely
- Keep answers short
- Ask follow-up questions
- Encourage the user
'''
    }
]

print("AI English Tutor Started!")

while True:

    # Listen from microphone
    with sr.Microphone() as source:
        print("\nListening...")

        audio = recognizer.listen(source)

    try:
        # Convert speech to text
        user_input = recognizer.recognize_google(audio)

        print("\nYou:", user_input)

        # Add user message to memory
        conversation.append({
            'role': 'user',
            'content': user_input
        })

        # Send to Ollama
        response = ollama.chat(
            model='llama3',
            messages=conversation
        )

        ai_reply = response['message']['content']

        print("\nAI:", ai_reply)

        # Save AI response
        conversation.append({
            'role': 'assistant',
            'content': ai_reply
        })

        # Speak response
        engine.say(ai_reply)
        engine.runAndWait()

    except Exception as e:
        print("Error:", e)