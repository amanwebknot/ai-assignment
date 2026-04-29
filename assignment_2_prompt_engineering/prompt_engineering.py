import ollama

prompts = {

    "zero_shot": """
Translate this sentence to French:
How are you?
""",

    "few_shot": """
English: Hello
French: Bonjour

English: Thank You
French: Merci

English: Good Morning
French:
""",

"role_prompt": """
You are a teacher of Maths.

Explain why 3 + 2 is this not equal to 6.
""",

    "structured_output": """
Return only valid JSON.

Person:
Aman Pandey is 22 years old.
Skills: MERN stack
"""
}

for key, prompt in prompts.items():


    print("\n====================")
    print(key.upper())

    response = ollama.chat(
        model="tinyllama",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful AI assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    print(response["message"]["content"])