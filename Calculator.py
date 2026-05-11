from main import config
import os
from agents import Agent, Runner, function_tool, result
from dotenv import load_dotenv
import requests

load_dotenv()
api_key = os.getenv("weather_api_key")

@function_tool
def Sub_func(x: int, y: int) -> int:
    return x - y

@function_tool
def Multiply_func(x: int, y: int) -> int:
    return x * y

@function_tool
def Divide_func(x: int, y: int) -> int:
    return x // y

@function_tool
def Add_func(x: int, y: int) -> int:
    return x + y

agent = Agent(
    name="Calculate_agent",
    instructions=("you are a helpful assistant that can perform basic arithmetic operations."),
    tools=[Add_func, Sub_func, Multiply_func, Divide_func]   
)  

result = Runner.run_sync(agent, 
                        "what is 2 + 5 ? /n what is 10 - 3 /n ? what is 4 * 6 ? /n what is 20 / 4 ?",
                         run_config=config)
print(result.final_output)
