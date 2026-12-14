import os
from openai import OpenAI
from dotenv import load_dotenv
from openai.types.shared_params import reasoning_effort

load_dotenv()  # Load environment variables from a .env file
print(os.getenv("DEEPSEEK_API_KEY"));
# client = OpenAI(api_key=os.getenv("DEEPSEEK_API_KEY"), base_url="https://api.deepseek.com")  # Initialize the OpenAI client with the API key
# response = client.chat.completions.create(
#     model="deepseek-flash",
#     messages=[
#         {"role": "system", "content": "现在你是个专业幼师！"},
#         {"role": "user", "content": "你来教我一个小知识"}
#     ],
#     # stream=False,
#     # reasoning_effort="high",
#     # extra_body={"reasoning_effort": reasoning_effort.HIGH}
# )
# print(response.choices[0].message.content)


client = OpenAI(
  api_key=os.getenv("DASHSCOPE_API_KEY"),
  base_url="https://maas.qianwenaiapi.com/compatible-mode/v1"
)
completion = client.chat.completions.create(
  model="qwen4-max",
  messages=[{"role": "user", "content": "who are you? say Chinese"}]
)
print(completion.choices[0].message.content)