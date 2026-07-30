from langchain_core.messages import HumanMessage

from graph import graph

config = {
    "configurable":{
        "thread_id":"user_1"
    }
}

response = graph.invoke(
    {
        "messages":[
            HumanMessage(
                content="What is the weather in Hyderabad?"
            )
        ]
    },
    config = config
)

# print(response["messages"][-2].content)
for message in response["messages"]:
    print("=" * 50)
    print(type(message).__name__)
    print(message)