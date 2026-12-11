import json
from openai import OpenAI
from dotenv import load_dotenv
from collections import Counter

load_dotenv()
client=OpenAI()

query=input("> ")

SYSTEM_PROMPT="""
return answer in strinct json format.
You are an ai assistant .
take the input as query and  return the  answer clearly
"""


answers=[]
for i in range(3):
    response = client.chat.completions.create(
        model="gpt-4.1",
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": query}
        ]
    )
    response_module= json.loads(response.choices[0].message.content)
    answer=response_module.get("answer")
    answers.append(answer)
counter=Counter(answers)
print(counter.most_common(1)[0][0])