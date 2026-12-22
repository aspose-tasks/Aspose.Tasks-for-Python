"""Read the task's total slack.

Source: Examples/CSharp/ExTsk.cs, GetSetTotalSlack.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    print(f"Total Slack: {task[Tsk.TOTAL_SLACK_TIME_SPAN]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
