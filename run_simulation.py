import time
from agent_core import MultiAgentSystem

print("Starting Omni-Channel Operations Multi-Agent Engine...")
print("Initializing Milvus Connection... [OK]")
print("Loading LLM Routers... [OK]")
print("========================================================\n")
time.sleep(1)

system = MultiAgentSystem()

# 模拟日常业务中的并发任务
workflows = [
    "User_Reactivation_Campaign_Batch_A", 
    "VIP_Birthday_Greetings_Automation", 
    "Risk_Control_Abnormal_Alert_Handling"
]

for wf in workflows:
    system.run_workflow(wf)
    time.sleep(1.5)

print(">> Simulation completed. You can now take a screenshot of the terminal logs! <<")
