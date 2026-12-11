from dotenv import load_dotenv
from openai import OpenAI
import json; 

load_dotenv()

client = OpenAI()
#Chain-of-thought prompting
SYSTEM_PROMPT="""
    You are a  helpful AI assistant who is specialised in resolving user query .
    For the given user input analyse the input and break doown the problem step by step

    The steps are  you get a user input , you analyse ,
    You think ,you think again and think for several times and then return the output with an explanation 

    Follow the steps in sequence that is "analyse","output","validate" and finally "result"

    Rules:
        1.Follow the string json output as per schema.
        2.Always perform one step at a time and wait for next input.
        2.Carefully analyse the query.

        output format:{{"step":"string","content":"string"}}

    Examples:
        Input:What is 2+2
        Output:{{"step":"analyse","content":"alright! The user is interested in math query and he is asking basic arithmetic question"}}
        Output:{{"step":"Think","content":"TO perform this addition ,I must go from lefft to right and add all operands}}
        Output:{{"Step":"Output","content":"4"}}
        Output:{{"step":"validate","content":"seems like 4 is ans for 2+2"}}
        Output:{{"step":"result","content":"2+2=4 and this is calculated by adding all numbers"}}
"""

# response=client.chat.completions.create(
#     model="gpt-4.1-mini",
#     response_format={"type":"json_object"},
#     messages=[
#         {"role":"system","content":SYSTEM_PROMPT},
#         {"role":"user","content":"WHat is 5/2*4-3 to the power 4"},
#         {"role":"assistant","content": json.dumps({"step":"analyse","content":"The user is asking to evaluate the mathematical expression 5/2*4-3 to the power 4, which involves division, multiplication, subtraction, and exponentiation."})},
#         {"role":"assistant","content": json.dumps({"step": "Think", "content": "To solve the expression 5/2*4 - 3^4, I need to follow the order of operations: first exponentiation, then multiplication and division from left to right, then subtraction."})}, 
#         {"role":"assistant","content": json.dumps({"step": "Output", "content": "First calculate 3^4 = 81. Then calculate 5/2 = 2.5. Next, multiply 2.5 * 4 = 10. Finally, subtract 81 from 10 to get 10 - 81 = -71."})}
        
#     ]

# )

# print(response.choices[0].message.content)

messages=[
    {"role":"system","content":SYSTEM_PROMPT}
] 

query=input(">")

messages.append({"role":"user","content":query})

while True:
    response=client.chat.completions.create(
        model="gpt-4.1",
        response_format={"type":"json_object"},
        messages=messages
    )
    messages.append({"role":"assistant","content":response.choices[0].message.content})
    parsed_response=json.loads(response.choices[0].message.content)

    if parsed_response.get("step") != "result":
        print("🧠:",parsed_response.get("content"))
        continue

    print("🤖:",parsed_response.get("content"))
    break