"""Set and reload material and non-material assignment rate scales.

Source: Examples/CSharp/ExAsn.cs, ReadWriteRateScaleForResourceAssignment.
"""
from pathlib import Path
from aspose.tasks import Asn, Project, RateScaleType, ResourceType, Rsc
from aspose.tasks.saving import SaveFileFormat
from aspose.tasks import OperationNotSupportedError


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    try:
        data_dir = Path(__file__).resolve().parents[2] / "Data"
        project = Project(data_dir / "New project 2013.mpp")
        task = project.root_task.children.add("t1")
        material_resource = project.resources.add("materialResource")
        material_resource[Rsc.TYPE] = ResourceType.MATERIAL
        non_material_resource = project.resources.add("nonMaterialResource")
        non_material_resource[Rsc.TYPE] = ResourceType.WORK
        material_assignment = project.resource_assignments.add(task, material_resource)
        material_assignment[Asn.UNITS] = 1.0 / 40
        material_assignment[Asn.RATE_SCALE] = RateScaleType.WEEK
        non_material_assignment = project.resource_assignments.add(task, non_material_resource)
        non_material_assignment[Asn.RATE_SCALE] = RateScaleType.WEEK
        path = output_dir / "ReadWriteRateScaleForResourceAssignment_out.mpp"
        project.save(path, SaveFileFormat.MPP)
        resaved = Project(path)
        print(resaved.resource_assignments.get_by_uid(2)[Asn.RATE_SCALE])
        print(resaved.resource_assignments.get_by_uid(3)[Asn.RATE_SCALE])
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
