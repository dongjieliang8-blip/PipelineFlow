"""Pipeline Analyzer Agent - Analyzes CI/CD pipeline configurations."""

import json
from ..utils import call_llm

SYSTEM_PROMPT = (
    "You are a CI/CD pipeline analysis expert. Given a pipeline YAML configuration, "
    "analyze its structure, identify stages, dependencies, potential bottlenecks, "
    "and provide a detailed report in JSON format."
)


def analyze(data):
    """Analyze a pipeline configuration and return structured insights.

    Args:
        data: dict containing at minimum a 'pipeline' key with the YAML config content,
              or a 'config' key with parsed pipeline stages.

    Returns:
        dict with keys: stages, dependencies, bottlenecks, summary, recommendations
    """
    pipeline_content = data.get("pipeline", "")
    if isinstance(pipeline_content, dict):
        import yaml
        pipeline_content = yaml.dump(pipeline_content)

    prompt = (
        "Analyze the following CI/CD pipeline configuration and return a JSON object "
        "with exactly these keys:\n"
        "- stages: list of stage names identified\n"
        "- dependencies: list of {from, to} dependency pairs\n"
        "- bottlenecks: list of identified bottlenecks or slow stages\n"
        "- summary: one-paragraph summary of the pipeline\n"
        "- recommendations: list of improvement suggestions\n\n"
        "Pipeline configuration:\n"
        "```yaml\n"
        f"{pipeline_content}\n"
        "```\n\n"
        "Return ONLY the JSON object, no extra text."
    )

    raw = call_llm(prompt, system_prompt=SYSTEM_PROMPT)
    try:
        result = json.loads(raw)
    except json.JSONDecodeError:
        result = {
            "stages": [],
            "dependencies": [],
            "bottlenecks": [],
            "summary": raw,
            "recommendations": [],
        }

    return result
