"""Security Gate Agent - Performs security audit on CI/CD pipelines."""

import json
from ..utils import call_llm

SYSTEM_PROMPT = (
    "You are a CI/CD security auditor. Given a pipeline configuration, identify "
    "security vulnerabilities, secret leaks, unsafe practices, and provide a "
    "security report with severity ratings in JSON format."
)


def analyze(data):
    """Perform security analysis on a pipeline configuration.

    Args:
        data: dict with keys:
            - pipeline: pipeline YAML content (string or dict)
            - optimized_config: optional optimized pipeline content

    Returns:
        dict with keys: vulnerabilities, secret_leaks, unsafe_practices, score, report
    """
    pipeline_content = data.get("optimized_config", data.get("pipeline", ""))
    if isinstance(pipeline_content, dict):
        import yaml
        pipeline_content = yaml.dump(pipeline_content)

    prompt = (
        "Perform a security audit on the following CI/CD pipeline configuration.\n\n"
        "Pipeline:\n"
        "```yaml\n"
        f"{pipeline_content}\n"
        "```\n\n"
        "Return a JSON object with exactly these keys:\n"
        "- vulnerabilities: list of {severity: critical/high/medium/low, description, "
        "location, fix_suggestion} objects\n"
        "- secret_leaks: list of potential secret exposures found\n"
        "- unsafe_practices: list of security anti-patterns\n"
        "- score: integer 0-100 representing overall security score\n"
        "- report: overall security assessment summary\n\n"
        "Return ONLY the JSON object, no extra text."
    )

    raw = call_llm(prompt, system_prompt=SYSTEM_PROMPT)
    try:
        result = json.loads(raw)
    except json.JSONDecodeError:
        result = {
            "vulnerabilities": [],
            "secret_leaks": [],
            "unsafe_practices": [],
            "score": 0,
            "report": raw,
        }

    return result
