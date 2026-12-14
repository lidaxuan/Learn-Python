import asyncio
import os
from agents import Agent, Runner
import config

agent = Agent(
    name="智能助手",
    instructions="你是一个表达意思清楚，还话不多的专业智能助手。",
    model=os.getenv("DASHSCOPE_API_MODEL"),
)

async def main():
    result = Runner.run_streamed(
        agent,
        "你是谁？写个300字的帖子，内容随便",
    )

    async for event in result.stream_events():
        # 只看原始事件，跳过 RunItemStreamEvent 等高层事件
        if event.type != "raw_response_event":
            continue

        # 所有 "xxx.delta" 事件都带 delta 字段，用 getattr 统一取；
        # 其他事件（如 response.completed）没有 delta，会被跳过
        delta = getattr(event.data, "delta", None)
        if delta is None:
            continue

        if event.data.type == "response.reasoning_summary_text.delta":
            # 思维链增量（qwen 默认开启思考）
            print(delta, end="", flush=True)
        elif event.data.type == "response.output_text.delta":
            # 正文增量
            print(delta, end="", flush=True)


if __name__ == "__main__":
    asyncio.run(main())
