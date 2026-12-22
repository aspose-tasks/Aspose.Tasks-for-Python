"""Compare task baselines.

Source: Examples/CSharp/ExTaskBaseline.cs, EqualsTaskBaseline.
"""
from pathlib import Path
from aspose.tasks import BaselineType, Project


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    project.set_baseline(BaselineType.BASELINE)
    baseline1 = list(task.baselines)[0]
    baseline2 = list(task.baselines)[0]
    print(f"Baseline Number 1: {baseline1.baseline_number}")
    print(f"Baseline Number 2: {baseline2.baseline_number}")
    print(f"Are baselines equal: {baseline1 == baseline2}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
