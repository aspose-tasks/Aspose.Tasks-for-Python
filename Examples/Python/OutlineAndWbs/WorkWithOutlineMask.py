"""Configure an outline mask.

Source: Examples/CSharp/ExOutlineMask.cs, WorkWithOutlineMask.
"""
from pathlib import Path
from aspose.tasks import ExtendedAttributeTask, OutlineCodeDefinition, OutlineValue, OutlineValueType, Project, MaskType, OutlineMask


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:WorkWithOutlineMask
    project = Project(data_dir / "OutlineValues2010.mpp")
    definition = OutlineCodeDefinition()
    definition.field_id = str(int(ExtendedAttributeTask.OUTLINE_CODE7))
    definition.alias = "My Outline Code"
    project.outline_codes.append(definition)
    mask = OutlineMask()
    mask.type = MaskType.CHARACTERS
    mask.separator = "/"
    mask.level = 1
    mask.length = 2
    definition.masks.append(mask)
    value = OutlineValue()
    value.value = "Text value 1"
    value.value_id = 1
    value.type = OutlineValueType.TEXT
    value.description = "Text value descr 1"
    definition.values.append(value)
    # ExEnd:WorkWithOutlineMask


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
