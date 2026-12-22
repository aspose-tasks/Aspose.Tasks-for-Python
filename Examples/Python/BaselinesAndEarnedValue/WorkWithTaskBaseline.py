"""Inspect task baseline information.

Source: Examples/CSharp/ExTaskBaseline.cs, WorkWithTaskBaseline.
"""
from pathlib import Path
from aspose.tasks import BaselineType, Project


def run(output_dir: Path):
    # ExStart:WorkWithTaskBaseline
    project = Project()
    task = project.root_task.children.add("Task")
    project.set_baseline(BaselineType.BASELINE)
    baseline = list(task.baselines)[0]
    print(f"Baseline Start: {baseline.start}")
    print(f"Baseline duration: {baseline.duration}")
    print(f"Baseline duration format: {baseline.duration.time_unit}")
    print(f"Is it estimated duration?: {baseline.estimated_duration}")
    print(f"Baseline Finish: {baseline.finish}")
    print(f"Interim: {baseline.interim}")
    print(f"Fixed Cost: {baseline.fixed_cost}")
    print(f"Number of timephased items: {len(baseline.timephased_data)}")
    for data in baseline.timephased_data:
        print(f" Uid: {data.uid}")
        print(f" Start: {data.start}")
        print(f" Finish: {data.finish}")
    # ExEnd:WorkWithTaskBaseline


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
