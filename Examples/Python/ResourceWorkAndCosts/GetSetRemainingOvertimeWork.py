"""Set and read the resource's remaining overtime work property.

Source: Examples/CSharp/ExRsc.cs, GetSetRemainingOvertimeWork.
"""
from pathlib import Path
from aspose.tasks import Project, Rsc, Prj, TimeUnitType


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.WORK_FORMAT] = TimeUnitType.DAY
    resource = project.resources.add("Resource")
    resource[Rsc.REMAINING_OVERTIME_WORK] = project.get_work(1)
    print(f"Remaining Overtime Work: {resource[Rsc.REMAINING_OVERTIME_WORK]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
