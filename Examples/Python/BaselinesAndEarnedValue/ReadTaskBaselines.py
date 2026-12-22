"""Read task baselines.

Source: Examples/CSharp/ExTask.cs, ReadTaskBaselines.
"""
from pathlib import Path
from aspose.tasks import BaselineType, Project, Tsk


def run(output_dir: Path):
    # ExStart:ReadTaskBaselines
    project = Project()
    task = project.root_task.children.add("Task")
    project.set_baseline(BaselineType.BASELINE)
    for baseline in task.baselines:
        print(f"Baseline duration is 1 day: {str(baseline.duration) == '1 day'}")
        print(f"BaselineStart is same as Task Start: {baseline.start == task[Tsk.START]}")
        print(f"BaselineFinish is same as Task Finish: {baseline.finish == task[Tsk.FINISH]}")
    # ExEnd:ReadTaskBaselines


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
