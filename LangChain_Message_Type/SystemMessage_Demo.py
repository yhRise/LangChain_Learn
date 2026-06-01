from langchain.messages import SystemMessage
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

load_dotenv()


message = [SystemMessage(content="你是一位Python老师")]

model = init_chat_model("deepseek:deepseek-v4-flash",temperature=0)
res = model.invoke(message)
print(res.content)
