import asyncio
import os
from agents import Agent, Runner
import config

agent = Agent(
    name="智能助手",
    instructions="你是一个表达意思清楚，还话不多的专业智能助手。",
    model=os.getenv("DASHSCOPE_API_MODEL"),
)


# 接下来创建一个异步函数

async def main():
    result = await Runner.run(agent, "1+1等于几？")

    print("第一轮的回答")
    print(result)


    history = result.to_input_list()

    print("\n历史会话")
    print(history)

    new_input = history + [{"role": "user", "content": "在加1呢？"}]


    result = await Runner.run(agent, new_input)
    print("第二轮的回答")
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
