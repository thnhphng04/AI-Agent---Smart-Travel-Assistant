from typing import Annotated
from typing_extensions import TypedDict
import os
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage
from tools import search_flights, search_hotels, calculate_budget
from dotenv import load_dotenv

load_dotenv()

# 1. Đọc System Prompt
with open("system_prompt.txt", "r", encoding="utf-8") as f:
    system_prompt = f.read()

# 2. Khai báo State
class AgentState(TypedDict):
    messages: Annotated[list, add_messages]

# 3. Khởi tạo LLM và Tools
tools_list = [search_flights, search_hotels, calculate_budget]
if not os.getenv("OPENAI_API_KEY"):
    raise RuntimeError("Missing OPENAI_API_KEY. Create a .env file with OPENAI_API_KEY=your_api_key.")

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
llm_with_tools = llm.bind_tools(tools_list)

# 4. Agent Node
def agent_node(state: AgentState):
    messages = state["messages"]
    # Đảm bảo SystemMessage luôn ở đầu nếu chưa có
    if not any(isinstance(m, SystemMessage) for m in messages):
        messages = [SystemMessage(content=system_prompt)] + messages
    
    response = llm_with_tools.invoke(messages)

    # Logging
    if hasattr(response, 'tool_calls') and response.tool_calls:
        for call in response.tool_calls:
            print(f"Gọi tool: {call['name']} {call['args']}")   
    else:
        print(f"Trả lời trực tiếp")
    return {"messages": [response]}

# 5. Xây dựng Graph
builder = StateGraph(AgentState)
builder.add_node("agent", agent_node)

tool_node = ToolNode(tools_list)
builder.add_node("tools", tool_node)

# Khai báo edges
builder.add_edge(START, "agent")
builder.add_conditional_edges("agent", tools_condition)
builder.add_edge("tools", "agent")

graph = builder.compile()

# 6. Chat loop
if __name__ == "__main__":
    print("=" * 60)
    print("TravelBuddy - Trợ lý du lịch thông minh!")
    print("Gõ q để thoát")
    print("=" * 60)

    # Khởi tạo sảnh chờ tin nhắn
    config = {"configurable": {"thread_id": "1"}} 

    while True:
        user_input = input("Bạn: ")
        if user_input.lower() in ("q", "quit", "exit"):
            break
        
        print("\nTravelBuddy đang suy nghĩ...")

        # Chạy graph bằng invoke
        inputs = {"messages": [HumanMessage(content=user_input)]}
        # Lưu ý: graph.invoke trả về toàn bộ state sau khi chạy xong
        result = graph.invoke(inputs)
        
        # Lấy tin nhắn cuối cùng để hiển thị
        final_message = result["messages"][-1]
        content = final_message.content
        if isinstance(content, list):
            content = "".join(part.get("text", "") for part in content if isinstance(part, dict) and "text" in part)
        print(f"\nTravelBuddy: {content}\n")
