from crewai import Task, Crew
from agents import researcher, writer, executor
import operator
from typing import TypedDict, Annotated, Optional
import json
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver

class AgentState(TypedDict):
    topic: str
    research: Optional[str]
    draft: Optional[str]
    feedback: Optional[str]
    scores: Optional[dict]
    average_score: Optional[float]
    final_output: Optional[str]
    iteration: Annotated[int, operator.add]

# NODES
def research_node(state: AgentState) -> AgentState:
    task = Task(
        description=f"Research the topic: {state['topic']}. Focus on market analysis, trends, and opportunities.",
        agent=researcher,
        expected_output="Structured JSON research report.",
    )
    crew = Crew(agents=[researcher], tasks=[task], verbose=False)
    result = crew.kickoff()
    return {"research": result}

def write_node(state: AgentState) -> AgentState:
    input_data = state['research']
    update = {}
    if state.get('feedback'):
        input_data += f" Refine based on this feedback: {state['feedback']}"
        update["iteration"] = 1
    task = Task(
        description=f"Write business plan and LinkedIn content based on: {input_data}",
        agent=writer,
        expected_output="JSON with business plan and LinkedIn posts"
    )
    crew = Crew(agents=[writer], tasks=[task], verbose=False)
    result = crew.kickoff()
    update["draft"] = result
    return update

# def critic_node(state: AgentState) -> AgentState:
#     task = Task(
#         description=f"Critique this draft: {state['draft']}",
#         agent=critic,
#         expected_output="JSON with scores and feedback"
#     )
#     crew = Crew(agents=[critic], tasks=[task], verbose=True)
#     result = crew.kickoff()
#     parsed = result.json()
#     #parsed = json.loads(result)
#     return {"feedback": parsed['feedback'], "scores": parsed['scores'], "average_score": parsed['average_score']}

def execute_node(state: AgentState) -> AgentState:
    task = Task(
        description=f"Format this final draft professionally: {state['draft']}",
        agent=executor,
        expected_output="Formatted Markdown and text output"
    )
    crew = Crew(agents=[executor], tasks=[task], verbose=False)
    result = crew.kickoff()
    return {"final_output": result}

# def decide_refine(state: AgentState) -> str:
#     if state['iteration'] >= 3:
#         return "executor"
#     if state.get("average_score", 0) >= 8:
#         return "executor"
#     return "write"

# Building Graph
def build_graph():
    workflow = StateGraph(AgentState)
    workflow.add_node("research", research_node)
    workflow.add_node("write", write_node)
    # workflow.add_node("critic", critic_node)
    workflow.add_node("executor", execute_node)

    # Edges Connect Nodes
    workflow.add_edge("research", "write")
    workflow.add_edge("write", "executor")
    workflow.add_edge("executor", END)

    workflow.set_entry_point("research")

    memory = MemorySaver()
    return workflow.compile(checkpointer=memory)