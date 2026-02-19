# from workflow import build_graph, AgentState
# import uvicorn

# # if __name__ == "__main__":
# #     # graph = build_graph()
#     # print("*** WELCOME TO FIN-AI ***")
#     # user_topic = input("\n\nPlease tell the topic of your interest for analysis: ")
#     # 
#     # initial_state: AgentState = {"topic": user_topic, "iteration": 0}
#     # config = {"configurable": {"thread_id": "1"}}
#     # final_state = graph.invoke(initial_state, config)
#     # print(final_state['draft'])
# uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)


# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
# from routers import api
# # from workflow import build_graph, AgentState # Not needed for the mock test


# app = FastAPI()

# origins  = ["http://localhost:3000"]


# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=origins,
#     allow_credentials=True,
#     allow_methods = ["*"],
#     allow_headers = ["*"],
# )

# app.include_router(api.router, prefix="/api", tags= ["API"])

# app.include_router(api.router, prefix="/api", tags= ["API"])
# if __name__ == "__main__":
#     # This starts the Uvicorn server. The `uvicorn.run` call must be inside the
#     # `if __name__ == "__main__"` block to prevent an infinite reload loop.
#     uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

# from workflow import build_graph, AgentState # Not needed for the mock test

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers import api  # make sure routers/api.py exists

app = FastAPI(
    title="Fin-AI Backend",
    version="1.0.0"
)

# Allow React frontend
origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]

# Proper CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API router
app.include_router(
    api.router,
    prefix="/api",
    tags=["API"]
)

# Health check route (important for testing server)
@app.get("/")
def root():
    return {"status": "Server is running successfully 🚀"}

# Run server
if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
