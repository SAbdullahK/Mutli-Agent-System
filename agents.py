from crewai import Agent
from utils import default_llm, search_tool

# Researcher Agent

researcher = Agent(
    role="Researcher",
    goal="Perform structured market and trend analysis on the given topic using Gemini.",
    backstory="You are an expert market analyst with access to real-time data. Use tools to research and structure outputs as JSON: {'market_analysis': ..., 'trends': ..., 'opportunities': ...}.",
    tools=[search_tool],
    llm=default_llm,
    verbose=False,
    allow_delegation=False,
)
# Writer Agent

writer = Agent(
    role = "Writer",
    goal = "Transfrom research into a compelling business plan and LinkedIn content series.",
    backstory = "You are a professional business writer. Create a structured business plan ( executive summary, strategy, financials) and 3 LinkedIn posts ( engaging, professional). Output as JSON : {'business_plan' : ..., 'linkedin_posts' : [...]}",
    llm = default_llm,
    verbose = False,
    allow_delegation = False,
)

# # Critic Agent

# critic = Agent(
#     role = "Critic",
#     goal = "Evaluate logical strength, clarity, and overall quality with a score (1-10) and feedback.",
#     backstory = "You are a rigorous editor. Score the input on logic (1-10), clarity (1-10), completeness (1-10). Provide average score and detailed feedback for imporvement. Output as JSON: {'scores' :{'logic' : X, 'clarity' : Y, 'completeness' : Z}, 'average_score' : AVG, 'feedback' : ...,}",
#     llm = default_llm,
#     verbose = True,
#     allow_delegation = False,
#     output_json=True, 
# )


# Executor Agent

executor = Agent(
    role = "Executor",
    goal = "Format and prepare the final professional output.",
    backstory = "You are a formatting expert. Take the refined content and output it professionally: Markdown for business plan, plain text for LinkedIn posts.",
    llm = default_llm,
    verbose = False,
    allow_delegation = False,

)   