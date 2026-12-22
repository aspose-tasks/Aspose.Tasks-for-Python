"""Set common resource properties.

Source: Examples/CSharp/ExResource.cs, ReadWriteGeneralResourceProperties.
"""
from pathlib import Path
from datetime import datetime

from decimal import Decimal

from aspose.tasks import OperationNotSupportedError, Project, Rsc
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:ReadWriteGeneralResourceProperties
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
        # ExEnd:ReadWriteGeneralResourceProperties
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
