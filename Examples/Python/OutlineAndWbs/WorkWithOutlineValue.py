"""Create text and duration outline values.

Source: Examples/CSharp/ExOutlineValue.cs, WorkWithOutlineValue.
"""
from pathlib import Path
from aspose.tasks import ExtendedAttributeTask, OutlineCodeDefinition, OutlineValue, OutlineValueType, Project, MaskType, OutlineMask, TimeUnitType


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart:WorkWithOutlineValue
    project = Project(data_dir / "OutlineValues2010.mpp")
    outline = OutlineCodeDefinition()
    outline.field_id = str(int(ExtendedAttributeTask.OUTLINE_CODE7))
    outline.alias = "My Outline Code"
    outline2 = OutlineCodeDefinition()
    outline2.field_id = str(int(ExtendedAttributeTask.OUTLINE_CODE7))
    outline2.alias = "My Outline Code 2"
    project.outline_codes.append(outline)
    mask = OutlineMask()
    mask.type = MaskType.CHARACTERS
    outline.masks.append(mask)
    value = OutlineValue()
    value.value = "Text value 1"
    value.value_id = 1
    print(f"Check value GUID: {value.value_guid}")
    value.type = OutlineValueType.TEXT
    value.description = "Text value descr 1"
    value.is_collapsed = False
    print(f"Check parent value id: {value.parent_value_id}")
    outline.values.append(value)
    value2 = OutlineValue()
    value2.duration_value = project.get_duration(1, TimeUnitType.HOUR)
    value2.value_id = 2
    outline2.values.append(value2)
    # ExEnd:WorkWithOutlineValue


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
