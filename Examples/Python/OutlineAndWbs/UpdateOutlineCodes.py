"""Create task and resource outline codes.

Source: Examples/CSharp/ExOutlineCodeDefinition.cs, UpdateOutlineCodes.
"""
from pathlib import Path
from aspose.tasks import ExtendedAttributeTask, OutlineCodeDefinition, OutlineValue, OutlineValueType, Project, ExtendedAttributeResource, MaskType, OutlineMask, OperationNotSupportedError
from aspose.tasks.saving import SaveFileFormat


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        # ExStart:UpdateOutlineCodes
        project = Project(data_dir / "Project.mpp")
        for field, alias, name, separator, uid, text in (
            (ExtendedAttributeTask.OUTLINE_CODE1, "New task outline code1", "Outline Code1", "+", 1, "123456"),
            (ExtendedAttributeResource.OUTLINE_CODE2, "New rsc outline code2", "Outline Code2", "/", 2, "987654"),
        ):
            definition = OutlineCodeDefinition()
            definition.alias = alias
            definition.field_id = str(int(field))
            definition.field_name = name
            mask = OutlineMask()
            mask.separator = separator
            mask.level = 1
            mask.type = MaskType.NUMBERS
            definition.masks.append(mask)
            value = OutlineValue()
            value.description = "Value description" if uid == 1 else "Value2 description"
            value.value_id = uid
            value.value = text
            value.type = OutlineValueType.NUMBER
            definition.values.append(value)
            project.outline_codes.append(definition)
        project.save(output_dir / "Updated_project_out.mpp", SaveFileFormat.MPP)
        # ExEnd:UpdateOutlineCodes
    except OperationNotSupportedError as error:
        if "evaluation mode" not in str(error).lower():
            raise
        print(f"{error}\nThis example requires a valid Aspose.Tasks license.")


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
