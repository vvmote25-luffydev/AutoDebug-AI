from typing import TypedDict

from langgraph.graph import StateGraph, START, END
from tools import retrieve_documentation


class DebugState(TypedDict):
    error_message: str
    code: str
    logs: str
    documentation: str
    analysis: str
    report: str


def analyze_error(state: DebugState) -> dict:
    error_message = state.get("error_message", "")
    logs = state.get("logs", "")
    combined_text = (error_message + "\n" + logs).strip()

    if not combined_text:
        analysis = "No error message or logs were provided."
    else:
        analysis = (
            "Error analysis completed using the supplied error message "
            "and logs. The workflow will search the local troubleshooting "
            "knowledge base for matching information."
        )

    return {"analysis": analysis}


def retrieve_docs(state: DebugState) -> dict:
    search_text = (
        state.get("error_message", "")
        + "\n"
        + state.get("logs", "")
    ).strip()

    documentation = retrieve_documentation(search_text)

    return {"documentation": documentation}


def generate_report(state: DebugState) -> dict:
    error_message = state.get("error_message", "").strip()
    code = state.get("code", "").strip()
    logs = state.get("logs", "").strip()
    documentation = state.get("documentation", "")
    analysis = state.get("analysis", "")

    if not error_message and not logs:
        report = (
            "# AutoDebug AI Report\n\n"
            "Please provide an error message or error logs to begin."
        )
    else:
        report = (
            "# AutoDebug AI - Debugging Report\n\n"
            "## 1. Reported Error\n"
            + (error_message or "No separate error message provided.")
            + "\n\n"
            "## 2. Initial Analysis\n"
            + analysis
            + "\n\n"
            "## 3. Troubleshooting Knowledge Base\n"
            + documentation
            + "\n\n"
            "## 4. Submitted Logs\n"
            + (logs if logs else "No logs provided.")
            + "\n\n"
            "## 5. Submitted Code\n"
            + (
                "```text\n" + code + "\n```"
                if code
                else "No code provided."
            )
            + "\n\n"
            "## 6. Important Note\n"
            "Recommendations are based on a local rule-based knowledge "
            "base. Verify suggested fixes against your actual API, code, "
            "and environment before applying them."
        )

    return {"report": report}


def build_agent():
    workflow = StateGraph(DebugState)

    workflow.add_node("analyze_error", analyze_error)
    workflow.add_node("retrieve_docs", retrieve_docs)
    workflow.add_node("generate_report", generate_report)

    workflow.add_edge(START, "analyze_error")
    workflow.add_edge("analyze_error", "retrieve_docs")
    workflow.add_edge("retrieve_docs", "generate_report")
    workflow.add_edge("generate_report", END)

    return workflow.compile()


debug_agent = build_agent()


def run_debugger(
    error_message: str,
    code: str = "",
    logs: str = ""
) -> str:
    initial_state: DebugState = {
        "error_message": error_message,
        "code": code,
        "logs": logs,
        "documentation": "",
        "analysis": "",
        "report": ""
    }

    result = debug_agent.invoke(initial_state)

    return result["report"]


if __name__ == "__main__":
    report = run_debugger(
        error_message="401 Unauthorized",
        code="response = requests.get(api_url)",
        logs="HTTP response status: 401"
    )

    print(report)
