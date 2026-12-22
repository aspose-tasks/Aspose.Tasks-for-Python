"""Use a read-only formula-based cost field.

Source: Examples/CSharp/ExExtendedAttribute.cs, CreateExtendedAttribute.
"""
from pathlib import Path
from decimal import Decimal

from aspose.tasks import CustomFieldType, ExtendedAttributeDefinition, ExtendedAttributeTask, Project, Tsk


def run(output_dir: Path):
    # ExStart:AccessReadOnlyCustomFieldValuesUsingFormulas
    project = Project()
    definition = ExtendedAttributeDefinition.create_task_definition(CustomFieldType.COST, ExtendedAttributeTask.COST1, "Cost ratio")
    definition.formula = "[Cost] / [Actual Cost]"
    project.extended_attributes.append(definition)
    task = project.root_task.children.add("Task")
    attribute = definition.create_extended_attribute()
    task.extended_attributes.append(attribute)
    print("Value is read only" if attribute.value_read_only else "Value is not read only")
    attribute.numeric_value = Decimal("-1000000")
    for cost, actual in ((None, None), (Decimal("100"), Decimal("120"))):
        if cost is not None:
            task[Tsk.COST] = cost
            task[Tsk.ACTUAL_COST] = actual
        value = "#Error" if attribute.is_error_value else attribute.numeric_value
        print(f"Cost is {task[Tsk.COST]}, Actual Cost is {task[Tsk.ACTUAL_COST]}, Custom attribute's value is {value}")
    # ExEnd:AccessReadOnlyCustomFieldValuesUsingFormulas


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
