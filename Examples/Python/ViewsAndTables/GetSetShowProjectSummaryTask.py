"""Set and read the project's show project summary task property.

Source: Examples/CSharp/ExPrj.cs, GetSetShowProjectSummaryTask.
"""
from pathlib import Path
from aspose.tasks import Project, Prj


def run(output_dir: Path):
    # ExStart
    project = Project()
    project[Prj.SHOW_PROJECT_SUMMARY_TASK] = True
    print(f"Show Project Summary Task: {project[Prj.SHOW_PROJECT_SUMMARY_TASK]}")
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
