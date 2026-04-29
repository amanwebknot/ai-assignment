from shared.llm import generate_response

prompt = """
Explain Artificial Intelligence in simple words.
"""

configs = [
    {"temperature": 0.0, "top_p": 0.1},
    {"temperature": 0.3, "top_p": 0.5},
    {"temperature": 0.7, "top_p": 0.9},
    {"temperature": 1.0, "top_p": 1.0},
]

for config in configs:

    print("\n====")
    print(config)

    output = generate_response(
        prompt,
        temperature=config["temperature"],
        top_p=config["top_p"]
    )

    print(output)
