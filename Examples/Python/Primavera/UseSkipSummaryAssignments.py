"""Skip summary task assignments during Primavera XML export.

Source: Examples/CSharp/SavingOptions/ExPrimaveraXmlSaveOptions.cs, UseSkipSummaryAssignments.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.saving import PrimaveraXmlSaveOptions


def run(output_dir: Path):
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart:UseSkipSummaryAssignments
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    project = Project(data_dir / "Blank2010.mpp")
    resource = project.resources.add("Resource")
    summary_task = project.root_task.children.add("Summary")
    summary_task.children.add("Task")
    project.resource_assignments.add(summary_task, resource)
    options = PrimaveraXmlSaveOptions()
    options.skip_summary_assignments = True
    project.save(output_dir / "UseSkipSummaryAssignments_out.xml", options)
    # ExEnd:UseSkipSummaryAssignments


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
