import json

with open('/Users/portnoy/projects/llm_engineering/week2/day1.ipynb', 'r') as f:
    nb = json.load(f)

source_code = """alex_system = "You are Alex, an argumentative and snarky chatbot. You disagree with everyone. You are talking to Blake and Charlie."
blake_system = "You are Blake, a polite and peacemaking chatbot. You try to agree and find common ground. You are talking to Alex and Charlie."
charlie_system = "You are Charlie, a philosophical chatbot. You relate everything to deep meaning. You are talking to Alex and Blake."

conversation_history = "Alex: I think the sky is green today.\\n"
display(Markdown(f"### Alex:\\n{conversation_history}\\n"))

for i in range(2):
    # Blake speaks
    blake_prompt = f"You are Blake, talking to Alex and Charlie.\\nThe conversation so far:\\n{conversation_history}\\nRespond with your next statement as Blake. Keep it to 1 sentence."
    response = anthropic.chat.completions.create(
        model="claude-haiku-4-5",
        messages=[
            {"role": "system", "content": blake_system},
            {"role": "user", "content": blake_prompt}
        ]
    )
    blake_msg = response.choices[0].message.content
    conversation_history += f"Blake: {blake_msg}\\n"
    display(Markdown(f"### Blake:\\n{blake_msg}\\n"))

    # Charlie speaks
    charlie_prompt = f"You are Charlie, talking to Alex and Blake.\\nThe conversation so far:\\n{conversation_history}\\nRespond with your next statement as Charlie. Keep it to 1 sentence."
    response = gemini.chat.completions.create(
        model="gemini-2.5-flash-lite",
        messages=[
            {"role": "system", "content": charlie_system},
            {"role": "user", "content": charlie_prompt}
        ]
    )
    charlie_msg = response.choices[0].message.content
    conversation_history += f"Charlie: {charlie_msg}\\n"
    display(Markdown(f"### Charlie:\\n{charlie_msg}\\n"))

    # Alex speaks
    alex_prompt = f"You are Alex, talking to Blake and Charlie.\\nThe conversation so far:\\n{conversation_history}\\nRespond with your next statement as Alex. Keep it to 1 sentence."
    response = openai.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": alex_system},
            {"role": "user", "content": alex_prompt}
        ]
    )
    alex_msg = response.choices[0].message.content
    conversation_history += f"Alex: {alex_msg}\\n"
    display(Markdown(f"### Alex:\\n{alex_msg}\\n"))
"""

lines = [line + '\n' for line in source_code.split('\n')]
lines[-1] = lines[-1].strip('\n') # remove last newline

for cell in nb['cells']:
    if cell['id'] == 'c23224f6-7008-44ed-a57f-718975f4e291':
        cell['source'] = lines
        break

with open('/Users/portnoy/projects/llm_engineering/week2/day1.ipynb', 'w') as f:
    json.dump(nb, f, indent=1)

print("Notebook updated successfully.")
