"""Set resource dates, rates and group, and save the project.

Source: Examples/CSharp/ExRsc.cs, ReadWriteGeneralResourceProperties.
"""
from pathlib import Path
from datetime import datetime
from decimal import Decimal
from aspose.tasks import Project, Rsc
from aspose.tasks.saving import SaveFileFormat
from aspose.tasks import OperationNotSupportedError


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    try:
        data_dir = Path(__file__).resolve().parents[2] / "Data"
        project = Project(data_dir / "UpdateResourceData.mpp")
        resource = project.resources.add("Rsc")
        resource[Rsc.START] = datetime(2020, 4, 1, 8)
        resource[Rsc.STANDARD_RATE] = Decimal("30")
        resource[Rsc.OVERTIME_RATE] = Decimal("45")
        resource[Rsc.GROUP] = "Workgroup1"
        print(f"Resource Start: {resource[Rsc.START]}")
        print(f"Resource Standard Rate: {resource[Rsc.STANDARD_RATE]}")
        print(f"Resource Overtime Rate: {resource[Rsc.OVERTIME_RATE]}")
        print(f"Resource Group: {resource[Rsc.GROUP]}")
        project.save(output_dir / "UpdateResourceData_out.mpp", SaveFileFormat.MPP)
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
