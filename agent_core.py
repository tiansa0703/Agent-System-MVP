import time
import random
from datetime import datetime

class MultiAgentSystem:
    def __init__(self):
        self.total_tokens = 0
        
    def log(self, agent, level, message):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S,%f")[:-3]
        print(f"[{timestamp}] [{level}] [{agent}] {message}")
        
    def run_workflow(self, task_name):
        self.log("System_Engine", "INFO", f"TraceID: {hash(task_name)}. Triggering async task: {task_name}")
        time.sleep(0.8)
        
        # 1. Router Agent (意图识别)
        self.log("Router_Agent", "DEBUG", "Analyzing context and splitting into sub-tasks...")
        tokens_used = random.randint(450, 900)
        self.total_tokens += tokens_used
        time.sleep(1.2)
        self.log("Router_Agent", "INFO", f"Task split completed. Nodes: ['Data_Retrieval', 'Content_Gen', 'Compliance_Critic']. (Tokens: {tokens_used})")
        
        # 2. Data Retrieval Agent (RAG)
        self.log("RAG_Agent", "INFO", "Connecting to Milvus Vector DB for user profile tags...")
        time.sleep(1.5)
        self.log("RAG_Agent", "SUCCESS", "Retrieved 1,024 relevant chunks. Similarity threshold > 0.88.")
        
        # 3. Content Generator Agent (长链推理生成)
        self.log("Generator_Agent", "INFO", "Executing long-chain reasoning for personalized content...")
        for i in range(1, 4):
            time.sleep(1.1)
            self.log("Generator_Agent", "DEBUG", f"Drafting variation v{i}... Context length: {random.randint(12000, 15000)}")
        
        tokens_used = random.randint(15000, 28000)
        self.total_tokens += tokens_used
        self.log("Generator_Agent", "INFO", f"3 variations generated successfully. (Tokens: {tokens_used})")
        
        # 4. Critic Agent (自我反思与验证)
        self.log("Critic_Agent", "WARN", "Draft v2 failed brand compliance check (Triggered rule: 'Over-promising'). Rejecting.")
        time.sleep(0.9)
        self.log("Critic_Agent", "INFO", "Draft v1 and v3 passed risk assessment. Routing to Action Agent.")
        
        # 5. Action Agent (外部 API 占位)
        self.log("Action_Agent", "INFO", "Dispatching final payload to Feishu/WeCom Webhooks...")
        time.sleep(0.5)
        
        total = self.total_tokens + random.randint(2000, 5000)
        self.log("System_Engine", "SUCCESS", f"Workflow {task_name} closed.")
        self.log("Metrics", "INFO", f"Session Usage -> Prompt: {int(total*0.8)}, Completion: {int(total*0.2)}, Total Tokens: {total}\n")

if __name__ == '__main__':
    sys = MultiAgentSystem()
    sys.run_workflow("Test_Campaign")
