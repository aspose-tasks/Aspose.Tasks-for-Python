"""Calculate a Boolean custom field.

Source: Examples/CSharp/ExExtendedAttribute.cs, CreateFlagExtendedAttribute.
"""
from pathlib import Path
from datetime import datetime

from aspose.tasks import CustomFieldType, ExtendedAttributeDefinition, ExtendedAttributeTask, Project, TimeUnitType, Tsk


def run(output_dir: Path):
    # ExStart:CreateFlagExtendedAttribute
    project = Project()
    definition = ExtendedAttributeDefinition.create_task_definition(CustomFieldType.FLAG, ExtendedAttributeTask.FLAG1, "Is Finished")
    definition.formula = "[% Complete] = 100"
    project.extended_attributes.append(definition)
    finished = project.root_task.children.add("Task")
    running = project.root_task.children.add("Task")
    for task in (finished, running):
        task[Tsk.START] = datetime(2020, 4, 21, 8)
        task[Tsk.DURATION] = project.get_duration(1, TimeUnitType.DAY)
        task[Tsk.FINISH] = datetime(2020, 4, 21, 17)
        task[Tsk.ACTUAL_START] = datetime(2020, 4, 21, 8)
    finished[Tsk.ACTUAL_DURATION] = project.get_duration(1, TimeUnitType.DAY)
    finished[Tsk.ACTUAL_FINISH] = datetime(2020, 4, 21, 17)
    finished[Tsk.PERCENT_COMPLETE] = 100
    print(running[Tsk.PERCENT_COMPLETE])
    running_flag = definition.create_extended_attribute()
    finished_flag = definition.create_extended_attribute()
    running.extended_attributes.append(running_flag)
    finished.extended_attributes.append(finished_flag)
    print(f"Alias: {definition.alias}")
    for label, attribute in (("Finished", finished_flag), ("Running", running_flag)):
        print(f"({label} Task) Field Id: {attribute.field_id}")
        print(f"({label} Task) Value: {attribute.flag_value}")
    assert finished_flag.flag_value
    assert not running_flag.flag_value
    # ExEnd:CreateFlagExtendedAttribute


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
