import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model as model
from pygments.lexers import templates
from langchain_core.messages import SystemMessage,HumanMessage

if __name__ == "__main__":
    load_dotenv()
    chat_ai_model = model("deepseek:deepseek-v4-flash",temperature = 0)

    maessage = [
        SystemMessage(
            content="你是一个Python老师@"
        ),
        HumanMessage(
            content="递归的实现"
        ),
    ]

    res = chat_ai_model.invoke(maessage)

    print(res.content)