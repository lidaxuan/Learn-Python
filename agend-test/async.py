import asyncio
import os
from agents import Agent,Runner
import config

# async def main():
#     print("Hello ...")
#     await asyncio.sleep(1.1)
#     print("... World!")


# print(main)
# asyncio.run(main())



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
    stream=True,
    # api_key=os.getenv("DASHSCOPE_API_KEY"),
    # api_base=os.getenv("DASHSCOPE_API_URL"),
)

# 同步方法
# result = Runner.run_sync(agent, "你是谁？")
# print(result.final_output)

# 异步方法，适合任务编排
async def main():
    result = await Runner.run(agent, "你是谁？写个100字的帖子，内容随便")

    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())

