"""PipelineFlow CLI - entry point for the CI/CD pipeline analysis tool."""

import os
import json
import click

from src.pipeline import PipelineFlowPipeline


@click.group()
def cli():
    """PipelineFlow - CI/CD Pipeline Analysis & Optimization Toolkit."""
    pass


@cli.command()
@click.option("--input", "-i", "input_path", required=True, help="Path to the pipeline YAML file to analyze.")
@click.option("--output", "-o", "output_path", default="report.json", help="Path to save the JSON report.")
def optimize(input_path, output_path):
    """Run the full pipeline optimization pipeline (analyze -> optimize -> secure -> debug)."""
    if not os.path.isfile(input_path):
        click.echo(f"Error: file not found - {input_path}", err=True)
        raise SystemExit(1)

    pipeline = PipelineFlowPipeline()
    results = pipeline.run(input_path)
    pipeline.save_report(output_path)

    # Print summary to console
    summary = results.get("summary", {})
    click.echo("\n--- PipelineFlow Summary ---")
    click.echo(f"  Input file:           {summary.get('input', 'N/A')}")
    click.echo(f"  Stages completed:     {summary.get('stages_completed', 0)}")
    click.echo(f"  Security score:       {summary.get('security_score', 'N/A')}")
    click.echo(f"  Bottlenecks found:    {summary.get('bottlenecks_found', 0)}")
    click.echo(f"  Vulnerabilities:      {summary.get('vulnerabilities_found', 0)}")
    click.echo(f"  Report saved to:      {output_path}")
    click.echo("---------------------------")


@cli.command()
@click.option("--report", "-r", "report_path", default="report.json", help="Path to the JSON report file.")
@click.option("--section", "-s", default=None, help="Show a specific section (analyzer|optimizer|security_gate|debug_advisor).")
def report(report_path, section):
    """View a previously generated PipelineFlow report."""
    if not os.path.isfile(report_path):
        click.echo(f"Error: report file not found - {report_path}", err=True)
        raise SystemExit(1)

    with open(report_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if section:
        if section not in data:
            click.echo(f"Error: section '{section}' not found in report.", err=True)
            raise SystemExit(1)
        click.echo(json.dumps(data[section], indent=2, ensure_ascii=False))
    else:
        # Show summary table
        summary = data.get("summary", {})
        click.echo("\n=== PipelineFlow Report ===")
        click.echo(json.dumps(data, indent=2, ensure_ascii=False))
        click.echo("===========================")


if __name__ == "__main__":
    cli()
