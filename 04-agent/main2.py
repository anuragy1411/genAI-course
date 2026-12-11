from dotenv import load_dotenv
from openai import OpenAI
import json

load_dotenv()
client=OpenAI()

def add(a:int,b:int):
    response=a+b
    return f"Addition of {a}and{b} is {response}"

available_tools={
    "add":add
}

SYSTEM_PROMPT="""
    You are a helpfull AI assistant hep in resolving user query.
    You work on start , plan , action , observe mode.

    from the given query and available tools , you have to plan the step by step execution based on planning.
    select the relevant tool from the available tool and based on the tool selection you perform the action to call the tool

    wait for the observation and from the given observation resolve the user query.


    rules:
    1.Always from perform step  by step execution and after completion of one ste wait for the other.
    2.give the output in given json format.
    3.Carefully analyse the query.

    Output Json format ={
        step:"string",
        content:"string",
        funtion:"string"
        input:"string"
    }

    Available tools={
    "add":perform addition of the input numbers given}

    Example:
    User query:What is the value of 2+2?
    Output={{"role":"plan",content":"The user ask for the arithmeti calculation of 2+2"}}
    Output={{"role":"plan","content":"from the given tool add tool is convenient for this calculation.}}
    Output={{"role":"action","function":"add","input":"2+2"}}
    Output={{"role":"observe","content":"adiiton of 2+2 is 4"}}
    Output={{"role":"output","content":"If we add 2 and 2 the result is 4}}
"""


messages=[{"role":"system","content":SYSTEM_PROMPT}]
while True:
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

        if parsed_response.get("step")=="plan":
                    print(f"🧠 : {parsed_response.get("content")}")
                    continue
        
        if(parsed_response.get("step")=="action"):
            tool_name=parsed_response.get("function")
            tool_input=parsed_response.get("input")

            print(f"⛏️:Calling Tool:{tool_name} with input { tool_input}")

            if available_tools.get(tool_name)!= False:
                output=available_tools[tool_name](tool_input)
                messages.append({"role":"user","content":json.dumps({"step":"observe","output":output})})
                continue

        if parsed_response.get("step")=="output":
            print(f"🤖: {parsed_response.get("content")}")
            break
