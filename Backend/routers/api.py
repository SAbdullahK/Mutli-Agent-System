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

    except Exception as e:
        return {"topic": topic, "response": f"Error running LangGraph or LLM: {str(e)}"}
