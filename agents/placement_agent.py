from langchain_core.messages import AIMessage
from Models.llm import llm
from knowledge_base.placement_kb import PLACEMENT_KB
 
def placement_agent(state):
 
    question = state["messages"][-1].content
 
    context = "\n".join(PLACEMENT_KB.values())
 
    result = llm.invoke(
        f"""
Context:
{context}
 
Question:
{question}
"""
    )
 
    return {
        **state,
        "messages": [
            AIMessage(content=result.content)
        ]
    }