"""Read the task's finish slack.

Source: Examples/CSharp/ExTsk.cs, GetSetFinishSlack.
"""
from pathlib import Path
from aspose.tasks import Project, Tsk


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    print(f"Finish Slack: {task[Tsk.FINISH_SLACK_TIME_SPAN]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
