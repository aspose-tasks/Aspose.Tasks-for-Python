"""Construct an extended attribute with an initial duration value.

Source: Examples/CSharp/ExExtendedAttributeDefinition.cs, WorkWithCreateExtendedAttributeDuration.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import CustomFieldType, ExtendedAttributeDefinition, ExtendedAttributeTask, Project, TimeUnitType, Tsk


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "Project2.mpp")
    task = project.root_task.children.add("Test")
    task[Tsk.START] = datetime(2020, 4, 22, 8)
    task[Tsk.DURATION] = project.get_duration(1, TimeUnitType.DAY)
    definition = ExtendedAttributeDefinition.create_task_definition(ExtendedAttributeTask.DURATION1, "Custom Duration")
    project.extended_attributes.append(definition)
    attribute = definition.create_extended_attribute(project.get_duration(2, TimeUnitType.DAY))
    task.extended_attributes.append(attribute)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
