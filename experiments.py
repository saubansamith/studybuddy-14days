
from studybuddy.llm import get_llm

question = "Explain what an API is."

experiments = {
    "Patient Teacher":
        "You are a patient teacher who explains concepts "
        "using simple language.",

    "Strict Examiner":
        "You are a strict examiner. Give precise, formal "
        "and technically accurate explanations.",

    "Cricket Friend":
        "You are a friendly person who explains technical "
        "concepts using cricket examples."
}

for role, system_prompt in experiments.items():

    print("\n" + "=" * 50)
    print(role)
    print("=" * 50)

    llm = get_llm(temperature=0)

    response = llm.invoke([
        ("system", system_prompt),
        ("human", question)
    ])

    print(response.content)


# Temperature comparison
print("\nTEMPERATURE COMPARISON")

for temperature in [0, 1]:

    print(f"\nTemperature: {temperature}")

    llm = get_llm(temperature=temperature)

    response = llm.invoke([
        ("system", experiments["Cricket Friend"]),
        ("human", question)
    ])

    print(response.content)
