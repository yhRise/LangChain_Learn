from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from dotenv import load_dotenv
from langchain.messages import HumanMessage
from langchain_classic.agents.output_parsers import tools

from Agent_Tool import get_weather

load_dotenv()

system_prompt = "你是一个乐于助人的助手，会使用工具来回答问题。"

if __name__ == '__main__':
    model = init_chat_model("deepseek:deepseek-v4-pro")

    #方式一:实现 agent 工具绑定
    """
    input = {"messages": [HumanMessage(
        content="杭州今天天气怎么样？"
    )]}
    agent = create_agent(model= model, tools=[get_weather],system_prompt=system_prompt)
    result = agent.invoke(input=input)

    for message in result["messages"]:
        print(message.content)
    """

    #方式二:
    tools = [
        {
            "type":"function",
            "function": {
                "name":"get_weather",
                "description":"查询指定城市的天气",
                "parameters":{
                    "type":"object",
                    "properties":{
                        "city":{
                            "type":"string",
                            "description":"城市名称，如 杭州、北京"
                        }
                    }

                },
                "required":["city"],
            }

        }
    ]
    c_model_bind_tools = model.bind_tools(tools)

    result = c_model_bind_tools.invoke(input="杭州今天天气怎么样？")



    print(result.tool_calls)
    print(result.content)

    print(result)

