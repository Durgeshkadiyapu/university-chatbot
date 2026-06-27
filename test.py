from langchain_core.messages import HumanMessage
from Nodes.extractor_profile import extractor_profile

 
test_state={
    "messages":[
        HumanMessage(
            content="Hi my name is jancy,register number 1122334cs,department IT"
        )
    ],
    "student_name": None,
    "register_no": None,
    "department": None,
 
    "query_category": " ",
    "kb_context": " "
}
 
result=extractor_profile(test_state)
print(result)