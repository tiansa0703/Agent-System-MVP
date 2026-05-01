from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel
from agent_core import MultiAgentSystem
import uvicorn

app = FastAPI(title="Operations Agent API")
system = MultiAgentSystem()

class TaskRequest(BaseModel):
    task_name: str
    user_id: str
    context: dict = {}

@app.post("/api/v1/trigger_agent")
async def trigger_agent(req: TaskRequest, background_tasks: BackgroundTasks):
    # 模拟将多 Agent 任务放入后台队列
    background_tasks.add_task(system.run_workflow, req.task_name)
    return {"status": "Task accepted", "task_id": "T-" + str(hash(req.task_name))[:8]}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
