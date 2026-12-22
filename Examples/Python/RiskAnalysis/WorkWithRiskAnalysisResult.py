"""Save a risk analysis report to a file and a binary stream.

Source: Examples/CSharp/ExRiskAnalysisResult.cs, WorkWithRiskAnalysisResult.
"""
from pathlib import Path
from aspose.tasks import Project
from aspose.tasks.riskanalysis import (
    ConfidenceLevel,
    ProbabilityDistributionType,
    RiskAnalysisSettings,
    RiskAnalyzer,
    RiskPattern,
)


def run(output_dir: Path):
    data_dir = Path(__file__).resolve().parents[2] / "Data"
    output_dir.mkdir(parents=True, exist_ok=True)
    # ExStart
    settings = RiskAnalysisSettings()
    settings.iterations_count = 200
    project = Project(data_dir / "Software Development Plan-1.mpp")
    task = project.root_task.children.get_by_id(17)

    # Set the distribution and optimistic/pessimistic duration percentages.
    pattern = RiskPattern(task)
    pattern.distribution = ProbabilityDistributionType.NORMAL
    pattern.optimistic = 70
    pattern.pessimistic = 130
    pattern.confidence_level = ConfidenceLevel.CL75
    settings.patterns.append(pattern)

    analyzer = RiskAnalyzer(settings)
    result = analyzer.analyze(project)
    # Save to a path or to a Python binary stream.
    result.save_report(output_dir / "AnalysisResult_out.pdf")
    with (output_dir / "AnalysisResult_out1.pdf").open("wb") as stream:
        result.save_report(stream)
    # ExEnd


if __name__ == "__main__":
    example = Path(__file__).resolve()
    run(example.parents[2] / "Output" / example.parent.name / example.stem)
