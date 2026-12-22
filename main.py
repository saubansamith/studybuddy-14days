
from studybuddy.llm import get_llm

# Initialize LLM
llm = get_llm(temperature=0.3)

# Send messages to the model
response = llm.invoke([
    (
        "system",
        "You are a patient teacher for absolute beginners."
    ),
    (
        "human",
        "Explain what an LLM is in 3 short lines."
    )
])

# Print AI response
print("My First LLM Response:")
print(response.content)
