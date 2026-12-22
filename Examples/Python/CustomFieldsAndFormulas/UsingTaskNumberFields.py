"""Recalculate a formula after changing a task field.

Source: Examples/CSharp/ExExtendedAttributeDefinition.cs, UsingTaskNumberFields.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import CustomFieldType, ExtendedAttributeDefinition, ExtendedAttributeTask, Project, Prj, Tsk


def run(output_dir: Path):
    # ExStart:UsingTaskNumberFields
    project = Project()
    project[Prj.START_DATE] = datetime(2020, 4, 27, 8)
    definition = ExtendedAttributeDefinition.create_task_definition(CustomFieldType.NUMBER, ExtendedAttributeTask.NUMBER1, "Custom")
    project.extended_attributes.append(definition)
    task = project.root_task.children.add("Task")
    attribute = definition.create_extended_attribute()
    task.extended_attributes.append(attribute)
    definition.alias = "Task number fields"
    definition.formula = "([Outline Level] + [Priority] + [% Complete])/2"
    print(attribute.numeric_value)
    task[Tsk.PERCENT_COMPLETE] = 50
    print(attribute.numeric_value)
    # ExEnd:UsingTaskNumberFields


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
