# from fastapi import APIRouter
# from pydantic import BaseModel
# # from llm_provider import

# router = APIRouter()

# def mock_llm(topic: str) -> str:
#     return f"This is a mocked response for topic '{topic}'"

# # Input Schema

# class TopicRequest(BaseModel):
#     topic :str

# # Output Schemas

# class LLMResponse(BaseModel):
#     topic : str
#     response : str

# @router.post("/generate", response_model=LLMResponse) 
# def generate_topic(request: TopicRequest): # Send topic to LLM (mocked for now) 
#     llm_text = mock_llm(request.topic) 
#     return {"topic": request.topic, "response": llm_text}


from fastapi import APIRouter
from pydantic import BaseModel
from workflow import build_graph, AgentState  # Import your graph & LLM
from llm_provider import default_llm

router = APIRouter()

# Input Schema
class TopicRequest(BaseModel):
    topic: str

# Output Schema
class LLMResponse(BaseModel):
    topic: str
    response: str

# Build LangGraph once at startup
graph = build_graph()

@router.post("/generate", response_model=LLMResponse)
def generate_topic(request: TopicRequest):
    topic = request.topic

    # Create initial state for LangGraph
    initial_state: AgentState = {
        "topic": topic,
        "iteration": 0
    }

    config = {"configurable": {"thread_id": "1"}}

    try:
        final_state = graph.invoke(initial_state, config)
        llm_output = default_llm.call(topic)
        response_text = getattr(llm_output, "text", str(llm_output)).strip()  # safely get text
        return {"topic": topic, "response": response_text}
    except Exception as e:
        return {"topic": topic, "response": f"Error: {str(e)}"}


    # try:
    #     # Run LangGraph
    #     final_state = graph.invoke(initial_state, config)

    #     # Decide LLM output
    #     # If LangGraph produces draft, use it; otherwise, call default LLM (Gemini or Colab)
    #     response_text = final_state.get("draft")
    #     if not response_text or response_text.strip() == "":
    #         response_text = default_llm.call(topic)

    #     return {"topic": topic, "response": response_text}

    except Exception as e:
        return {"topic": topic, "response": f"Error running LangGraph or LLM: {str(e)}"}
