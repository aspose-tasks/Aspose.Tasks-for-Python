"""Modify and copy outline values.

Source: Examples/CSharp/ExOutlineValueCollection.cs, WorkWithOutlineValueCollection.
"""
from pathlib import Path
from aspose.tasks import ExtendedAttributeTask, OutlineCodeDefinition, OutlineValue, OutlineValueType, Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "OutlineValues2010.mpp")
    for code in project.outline_codes:
        code.values.clear()
    definition = OutlineCodeDefinition()
    definition.alias = "New task outline code1"
    definition.field_id = str(int(ExtendedAttributeTask.OUTLINE_CODE1))
    definition.field_name = "Outline Code1"
    value = OutlineValue()
    value.description = "Value description"
    value.value_id = 1
    value.value = "123456"
    value.type = OutlineValueType.NUMBER
    definition.values.append(value)
    project.outline_codes.append(definition)
    definition.values[0].value = "654321"
    for item in definition.values:
        print(f"Value: {item.value}\nValue Id: {item.value_id}\nValue Guid: {item.value_guid}\n")
    if value in definition.values:
        definition.values.remove(value)
    definition.values.insert(0, value)
    print(f"Index of inserted value: {definition.values.index(value)}")
    del definition.values[len(definition.values) - 1]
    other = OutlineCodeDefinition()
    other.alias = "New outline code 2"
    other.field_id = str(int(ExtendedAttributeTask.OUTLINE_CODE2))
    other.field_name = "Outline Code2"
    other.values.extend(list(definition.values))
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
