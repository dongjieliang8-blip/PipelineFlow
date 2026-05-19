"""Debug Advisor Agent - Diagnoses pipeline failures and provides fix suggestions."""

import json
from ..utils import call_llm

SYSTEM_PROMPT = (
    "You are a CI/CD pipeline debugging expert. Given pipeline configuration and/or "
    "error logs, diagnose the root cause of failures and provide actionable fix "
    "suggestions in JSON format."
)


def analyze(data):
    """Diagnose pipeline issues and suggest fixes.

    Args:
        data: dict with keys:
            - pipeline: pipeline YAML content
            - errors: optional list of error messages or logs
            - security: optional security analysis results
            - failed_stage: optional name of the stage that failed

    Returns:
        dict with keys: root_causes, fix_steps, affected_stages, prevention_tips
    """
    pipeline_content = data.get("pipeline", "")
    if isinstance(pipeline_content, dict):
        import yaml
        pipeline_content = yaml.dump(pipeline_content)

    errors = data.get("errors", [])
    security = data.get("security", {})
    failed_stage = data.get("failed_stage", "unknown")

    prompt = (
        "Diagnose the following CI/CD pipeline failure and provide debugging guidance.\n\n"
        "Pipeline:\n"
        "```yaml\n"
        f"{pipeline_content}\n"
        "```\n\n"
        f"Failed stage: {failed_stage}\n"
        f"Error messages / logs:\n{json.dumps(errors, ensure_ascii=False)}\n\n"
        f"Security analysis:\n{json.dumps(security, indent=2, ensure_ascii=False)}\n\n"
        "Return a JSON object with exactly these keys:\n"
        "- root_causes: list of likely root causes with confidence levels\n"
        "- fix_steps: list of ordered steps to fix the issue\n"
        "- affected_stages: list of stages that may be impacted\n"
        "- prevention_tips: list of tips to prevent this issue in the future\n\n"
        "Return ONLY the JSON object, no extra text."
    )

    raw = call_llm(prompt, system_prompt=SYSTEM_PROMPT)
    try:
        result = json.loads(raw)
    except json.JSONDecodeError:
        result = {
            "root_causes": [],
            "fix_steps": [],
            "affected_stages": [],
            "prevention_tips": [],
        }

    return result
