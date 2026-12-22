"""Pass a Python cancellation event to project loading.

Source: Examples/CSharp/ExLoadOptions.cs, WorkWithLoadOptionsWithCancellationToken.
"""
from pathlib import Path
from threading import Event

from aspose.tasks import LoadOptions, Project, Tsk


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    # ExStart
    options = LoadOptions()
    cancel = Event()
    options.cancellation_token = cancel
    # Another thread can call cancel.set() to cancel loading.
    project = Project(data_dir / "PrimaveraProject.xml", options)
    # ExEnd
    for task in project.enumerate_all_child_tasks():
        print(task[Tsk.NAME])


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
