"""Read task baseline hash codes.

Source: Examples/CSharp/ExTaskBaseline.cs, GetHashCodeTaskBaseline.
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
    print(f"Baseline 1 Number: {int(baseline1.baseline_number)} Hash Code: {hash(baseline1)}")
    print(f"Baseline 2 Number: {int(baseline2.baseline_number)} Hash Code: {hash(baseline2)}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
