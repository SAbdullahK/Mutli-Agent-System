from crewai import Agent
from llm_provider import default_llm, search_tool

# Researcher Agent

researcher = Agent(
    role="Researcher",
    goal="Provide a concise paragraph summarizing market trends and opportunities on the given topic.",
    backstory="You are an expert market analyst. Research the topic and produce a short, clear paragraph of insights. Do NOT output nested JSON or long lists.",
    tools=[search_tool],
    llm=default_llm,
    verbose=False,
    allow_delegation=False,
)

# Writer Agent

writer = Agent(
    role="Writer",
    goal="Transform the research paragraph into a professional business insight paragraph and optional LinkedIn snippet.",
    backstory="You are a professional business writer. Format the research paragraph clearly and concisely. Output a single paragraph for business insight and optionally a short LinkedIn-style post. Avoid JSON nesting.",
    llm=default_llm,
    verbose=False,
    allow_delegation=False,
)
