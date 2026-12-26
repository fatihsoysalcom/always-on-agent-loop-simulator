import time
import random

class AlwaysOnAgent:
    """
    Simulates a 2026-style Always-On AI Agent architecture (like Dots, Muse, or Grok Bot).
    Instead of waiting for user input, the agent runs in a continuous proactive loop,
    evaluating context, detecting triggers, and executing tasks autonomously.
    """
    def __init__(self, name: str, check_interval: int = 2):
        self.name = name
        self.check_interval = check_interval
        self.running = True

    def perceive(self):
        """Simulates background ingestion of context (e.g., APIs, RSS, system metrics)."""
        events = [
            {"type": "email", "content": "Urgent patch release available", "priority": "high"},
            {"type": "market", "content": "Stock volatility detected in sector X", "priority": "medium"},
            {"type": "idle", "content": "System state normal", "priority": "low"}
        ]
        return random.choice(events)

    def decide(self, event):
        """Simulates LLM-based reasoning and decision making."""
        print(f"[{self.name}] Perceived event [{event['type']}]: {event['content']}")
        if event['priority'] == 'high':
            return "execute_immediate_action"
        elif event['priority'] == 'medium':
            return "log_and_notify_user"
        return "noop"

    def act(self, decision, event):
        """Executes the proactive decision autonomously."""
        if decision == "execute_immediate_action":
            print(f"---> ACTION: Autonomous remediation triggered for: {event['content']}\n")
        elif decision == "log_and_notify_user":
            print(f"---> ACTION: Summarizing and queueing notification for user digest.\n")
        else:
            print(f"---> ACTION: No action required. Continuing background monitoring.\n")

    def run(self):
        print(f"=== {self.name} (Always-On Agent) Initialized & Running ===")
        print("Press Ctrl+C to stop.")
        try:
            while self.running:
                # 1. Continuous Perception Cycle
                event = self.perceive()
                # 2. Proactive Reasoning
                decision = self.decide(event)
                # 3. Autonomous Execution
                self.act(decision, event)
                
                time.sleep(self.check_interval)
        except KeyboardInterrupt:
            print(f"\n[{self.name}] Shutting down gracefully.")

if __name__ == "__main__":
    # Instantiate an always-on proactive agent
    agent = AlwaysOnAgent(name="Muse-Core-Agent", check_interval=1)
    agent.run()
