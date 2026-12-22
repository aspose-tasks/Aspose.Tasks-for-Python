"""Read timephased resource work and cost.

Source: Examples/CSharp/ExResource.cs, ReadResourceTimephasedData.
"""
from pathlib import Path
from aspose.tasks import Prj, Project, TimephasedDataType


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:ReadResourceTimephasedData
    project = Project(data_dir / "ResourceTimephasedData.mpp")
    resource = project.resources.get_by_uid(1)
    start, finish = project[Prj.START_DATE], project[Prj.FINISH_DATE]
    print("Timephased data of ResourceWork")
    for td in resource.get_timephased_data(start, finish):
        print(f"Start: {td.start.date()} Work: {td.value}")
    print("Timephased data of ResourceCost")
    for td in resource.get_timephased_data(start, finish, TimephasedDataType.RESOURCE_COST):
        print(f"Start: {td.start.date()} Cost: {td.value}")
    # ExEnd:ReadResourceTimephasedData


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
