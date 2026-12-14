import asyncio
import base64
import os
from agents import Agent, Runner
import config



def image_to_base64(image_path):
    with open(image_path, "rb") as image_file:
        image_data = image_file.read()

        base64_data = base64.b64encode(image_data)

        return base64_data.decode('utf-8')
        # return base64.b64encode(image_file.read()).decode('utf-8')


agent = Agent(
    name="智能助手",
    instructions="你是一个表达意思清楚，还话不多的专业智能助手。",
    model=os.getenv("DASHSCOPE_API_MODEL"),
)

async def main():
    path = image_to_base64("test_64x64.png")
    url = f"data:image/png;base64,{path}"

    user_input  = [
        {
            "role": "user",
            "content": [
                {
                    "type": "input_image",
                    "image_url": url
                },
                {
                    "type": "input_text",
                    "text": "请描述图片中占比最多的两个颜色。"
                }
            ]
        }
    ]

    result = await Runner.run(agent, user_input)

    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
