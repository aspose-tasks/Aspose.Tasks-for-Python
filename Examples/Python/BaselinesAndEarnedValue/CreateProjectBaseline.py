"""Create a project baseline.

Source: Examples/CSharp/ExProject.cs, CreateProjectBaseline.
"""
from pathlib import Path
from datetime import timedelta

from aspose.tasks import BaselineType, Project, TimeUnitType, Tsk


def run(output_dir: Path):
    # ExStart:CreateProjectBaseline
    project = Project()
    task = project.root_task.children.add("Task")
    task[Tsk.WORK] = project.get_duration(timedelta(hours=8), TimeUnitType.DAY)
    project.root_task.children.add("Task2")
    project.set_baseline(BaselineType.BASELINE)
    baseline = list(task.baselines)[0]
    print(f"Baseline start: {baseline.start}")
    print(f"Baseline finish: {baseline.finish}")
    print(f"Baseline duration: {baseline.duration}")
    print("Baseline timephased data:")
    for td in baseline.timephased_data:
        print(f"[{td.timephased_data_type}] {td.start} - {td.finish}, {td.value}")
    # ExEnd:CreateProjectBaseline


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
