"""Modify and copy task outline codes.

Source: Examples/CSharp/ExOutlineCodeCollection.cs, WorkWithOutlineCodeCollection.
"""
from pathlib import Path
from aspose.tasks import ExtendedAttributeTask, OutlineCodeDefinition, OutlineValue, OutlineValueType, Project, OutlineCode, Tsk
from aspose.tasks.util import ChildTasksCollector, TaskUtils


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    project = Project(data_dir / "OutlineCodes2003.mpp")
    collector = ChildTasksCollector()
    TaskUtils.apply(project.root_task, collector, 0)
    for task in collector.tasks:
        if task[Tsk.ID] == 0:
            continue
        print(f"Print outline codes for the {task[Tsk.NAME]} task.")
        print(f"Count of outline codes: {len(task.outline_codes)}")
        for code in task.outline_codes:
            print(f"Field Id: {code.field_id}\nValue Id: {code.value_id}\nValue Guid: {code.value_guid}\n")

    def add_definition(project):
        definition = OutlineCodeDefinition()
        definition.field_id = str(int(ExtendedAttributeTask.OUTLINE_CODE3))
        definition.alias = "My Outline Code"
        project.outline_codes.append(definition)
        value = OutlineValue()
        value.type = OutlineValueType.TEXT
        value.value = "Val1"
        value.description = "Descr1"
        value.value_id = 1
        definition.values.append(value)
        return definition, value

    definition, value = add_definition(project)
    task = project.root_task.children.get_by_uid(2)
    codes = task.outline_codes

    def make_code(uid):
        code = OutlineCode()
        code.field_id = definition.field_id
        code.value_id = uid
        code.value_guid = str(value.value_guid).upper()
        return code

    codes.append(make_code(1))
    codes.insert(0, make_code(0))
    code2 = make_code(2)
    codes.insert(0, code2)
    del codes[codes.index(code2)]
    codes.insert(2, code2)
    print(f"Is outline codes contains the inserted value: {code2 in codes}")
    assert code2 in codes
    other_project = Project(data_dir / "OutlineCodes2003.mpp")
    other_task = other_project.root_task.children.get_by_id(2)
    add_definition(other_project)
    other_task.outline_codes.extend(list(codes))
    del other_task.outline_codes[0]
    while other_task.outline_codes:
        other_task.outline_codes.remove(other_task.outline_codes[0])
    codes.clear()
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
