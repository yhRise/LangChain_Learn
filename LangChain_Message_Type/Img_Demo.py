from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
load_dotenv()

model = init_chat_model("deepseek:deepseek-v4-flash")

# 使用 URL 直接引用在线图片
messages = [
    {
        "role": "user",
        "content": [
            {"type": "text", "text": "这张图描述了什么内容？"},
            {
                "type": "image_url",
                "image_url": {"url": "https://www.runoob.com/wp-content/uploads/2024/01/logo.png"}
            }
        ]
    }
]

response = model.invoke(messages)
print(response.content)