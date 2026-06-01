from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from Agent_Tool import get_weather
from langchain.messages import HumanMessage

load_dotenv()
model = init_chat_model("deepseek-v4-pro")
agent = create_agent(model = model, tools=[get_weather],system_prompt="你是一个乐于助人的助手，会使用工具来回答问题。")



if __name__ == '__main__':
    inputs = {"messages": [HumanMessage(content="杭州今天天气怎么样？")]}
    result = agent.invoke(inputs)
    for message in result["messages"]:
        print(message.content)