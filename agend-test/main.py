import os

from agents import Agent,Runner
import config


agent = Agent(
    name="智能助手",
    instructions="你是一个表达意思清楚，还话不多的专业智能助手。",
    model=os.getenv("DASHSCOPE_API_MODEL"),
    # tools=[],
    # temperature=0.7,
    # top_p=1,
    # frequency_penalty=0,
    # presence_penalty=0,
    # stop=None,
    # stream=False,
    # api_key=os.getenv("DASHSCOPE_API_KEY"),
    # api_base=os.getenv("DASHSCOPE_API_URL"),
)

result = Runner.run_sync(agent, "你是谁？")

print(result.final_output)

