"""Read and clear task baselines.

Source: Examples/CSharp/ExTaskBaselineCollection.cs, WorkWithBaselineCollection.
"""
from pathlib import Path
from aspose.tasks import BaselineType, Project


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    project.set_baseline(BaselineType.BASELINE)
    print(f"Count of task baselines: {len(task.baselines)}")
    for baseline in task.baselines:
        print(f"Baseline duration: {baseline.duration}")
        print(f"Baseline start: {baseline.start}")
        print(f"Baseline finish: {baseline.finish}")
    for baseline in list(task.baselines):
        task.baselines.remove(baseline)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
