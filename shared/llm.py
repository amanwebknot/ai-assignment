import ollama

def generate_response(prompt, temperature=0.7, top_p=0.9):

    response = ollama.chat(
        model="phi3",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        options={
            "temperature": temperature,
            "top_p": top_p
        }
    )

    return response["message"]["content"]
