"""Read assignment baselines.

Source: Examples/CSharp/ExResourceAssignment.cs, GetResourceAssignmentBaselines.
"""
from pathlib import Path
from aspose.tasks import BaselineType, Project


def run(output_dir: Path):
    # ExStart
    project = Project()
    task = project.root_task.children.add("Task")
    resource = project.resources.add("Resource")
    assignment = project.resource_assignments.add(task, resource)
    project.set_baseline(BaselineType.BASELINE)
    for baseline in assignment.baselines:
        print(f"Baseline Start: {baseline.start}")
        print(f"Baseline Finish: {baseline.finish}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
