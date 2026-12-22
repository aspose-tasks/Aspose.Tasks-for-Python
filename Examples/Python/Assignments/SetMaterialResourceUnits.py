"""Set weekly material consumption.

Source: Examples/CSharp/ExAsn.cs, SetMaterialResourceUnits.
"""
from pathlib import Path
from aspose.tasks import Asn, Project, RateScaleType, ResourceType, Rsc
from aspose.tasks import OperationNotSupportedError


def run(output_dir: Path):
    # ExStart
    try:
        data_dir = Path(__file__).resolve().parents[2] / "Data"
        project = Project(data_dir / "New project 2013.mpp")
        task = project.root_task.children.add("t1")
        material_resource = project.resources.add("materialResource")
        material_resource[Rsc.TYPE] = ResourceType.MATERIAL
        assignment = project.resource_assignments.add(task, material_resource)
        assignment.set_material_resource_units(1.0, RateScaleType.WEEK)
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
