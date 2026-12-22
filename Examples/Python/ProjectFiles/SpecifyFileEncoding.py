"""Read a Primavera XER file with Windows-1251 encoding.

Source: Examples/CSharp/ExLoadOptions.cs, SpecifyFileEncoding.
"""
from pathlib import Path
from aspose.tasks import LoadOptions, PrimaveraReadOptions, Project, Tsk


def run(output_dir: Path):
    # ExStart:SpecifyFileEncoding
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    options = LoadOptions()
    options.encoding = "windows-1251"
    options.primavera_read_options = PrimaveraReadOptions()
    project = Project(data_dir / "encoding1251.xer", options)
    for task in project.enumerate_all_child_tasks():
        print(task[Tsk.NAME])
    # ExEnd:SpecifyFileEncoding


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
