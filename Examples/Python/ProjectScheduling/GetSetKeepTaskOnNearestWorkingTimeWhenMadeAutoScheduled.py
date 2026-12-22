"""Set and read the project's keep task on nearest working time when made auto scheduled property.

Source: Examples/CSharp/ExPrj.cs, GetSetKeepTaskOnNearestWorkingTimeWhenMadeAutoScheduled.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.KEEP_TASK_ON_NEAREST_WORKING_TIME_WHEN_MADE_AUTO_SCHEDULED] = True
    print(f"Keep Task On Nearest Working Time When Made Auto Scheduled: {project[Prj.KEEP_TASK_ON_NEAREST_WORKING_TIME_WHEN_MADE_AUTO_SCHEDULED]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
