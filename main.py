from workflow import build_graph, AgentState

if __name__ == "__main__":
    graph = build_graph()
    print("*** WELCOME TO FIN-AI ***")
    user_topic = input("\n\nPlease tell the topic of your interest for analysis: ")
    
    initial_state: AgentState = {"topic": user_topic, "iteration": 0}
    config = {"configurable": {"thread_id": "1"}}
    final_state = graph.invoke(initial_state, config)
    print(final_state['final_output'])