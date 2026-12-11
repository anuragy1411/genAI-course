from dotenv import load_dotenv
from openai import OpenAI
from datetime import datetime
import json
import requests


load_dotenv()

client = OpenAI()

def get_weather(city: str):
    #Api call to get weather
    url=f"https://wttr.in/{city}?format=%C+%t"
    response=requests.get(url)

    if response.status_code==200:
        return f"The weather in {city} is {response.text.strip()}."

    return f"Something went wrong with status {response.status_code}"
    

available_tools={
    "get_weather":get_weather
}

SYSTEM_PROMPT=f"""
    You are a helpfull AI Assistant in resolving user query.
    Your work on start, plan ,action ,observe mode.

    for the given user query and available tools, plan the step by step exectution, based on the plannning.
    Select the relevant tool from the available tool and based on the tool selection you perform an action to call the tool

    wait for the observation and based on the observation from the tool call resolve the user query.

    Rules:
            1.Follow the string json output as per schema.
            2.Always perform one step at a time and wait for next input.
            3.Carefully analyse the query.
    Output JSON format:
    {{
        "step":"string",
        "content":"string",
        "function":"the name of funtion is the step in action",
        "input":"the input parameter for the funtion"
    }}
    
    Available Tools:
    -"get_weather": Takes a city name as an input and returns the current weather for the city


    Examples:
    User query : What is the weather of varansi?
    Output:{{ "step":"plan","content":"The user is interested in weather data of varanasi"}}
    Output:{{ "step":"plan","content":"From the available tools I should call get_weather"}}
    Output:{{ "step":"action","function":"get_weather","input":"varanasi"}}
    Output:{{ "Step":"observe","Output":"32 degrees celcius}}
    Output:{{ "step":"output","content":"the whether for varanasi seems to be 32 degrees,}}
"""

messages=[
    {"role":"system","content":SYSTEM_PROMPT}
]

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
        parsed_response = json.loads(response.choices[0].message.content)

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

