from app.agents.writer.agent import WriterAgent
from app.orchestrator.state import TaskState


class ReportWorkflow:
    def __init__(self, writer: WriterAgent) -> None:
        self.writer = writer

    def run(self, state: TaskState) -> TaskState:
        state.current_step = "writing"
        return self.writer.run(state)
