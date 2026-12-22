"""Modify and copy outline code definitions.

Source: Examples/CSharp/ExOutlineCodeDefinitionCollection.cs, WorkWithOutlineCodeDefinitionCollection.
"""
from pathlib import Path
from aspose.tasks import ExtendedAttributeTask, OutlineCodeDefinition, Project


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "OutlineCodes.mpp")
    codes = project.outline_codes
    print(f"Count of outline code definitions: {len(codes)}")
    for code in codes:
        print(f"Field Name: {code.field_name}\nAlias: {code.alias}\n")
    first = OutlineCodeDefinition()
    first.field_id = str(int(ExtendedAttributeTask.OUTLINE_CODE3))
    first.alias = "My Outline Code"
    second = OutlineCodeDefinition()
    second.field_id = str(int(ExtendedAttributeTask.OUTLINE_CODE1))
    second.alias = "My Outline Code 2"
    codes.append(first)
    codes.insert(0, second)
    codes[codes.index(first)].alias = "New Alias"
    if first in codes:
        codes.remove(first)
    del codes[0]
    other = Project(data_dir / "Blank2010.mpp")
    other.outline_codes.clear()
    other.outline_codes.extend(list(codes))
    for definition in list(other.outline_codes):
        other.outline_codes.remove(definition)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
