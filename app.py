import gradio as gr

from agent import run_debugger


def analyze_error(error_message, code, logs):
    if not error_message.strip() and not logs.strip():
        return "Please enter an error message or error logs."

    try:
        report = run_debugger(
            error_message=error_message,
            code=code,
            logs=logs
        )
        return report

    except Exception as error:
        return f"An error occurred while analyzing the issue:\n{error}"


with gr.Blocks(title="AutoDebug AI") as demo:

    gr.Markdown(
        """
        # 🛠️ AutoDebug AI
        ### Autonomous API Debugging Assistant

        Enter your API error, code, and logs to receive
        troubleshooting suggestions.
        """
    )

    with gr.Row():

        with gr.Column():
            error_input = gr.Textbox(
                label="Error Message",
                placeholder="Example: 401 Unauthorized",
                lines=2
            )

            code_input = gr.Textbox(
                label="Your Code",
                placeholder="Paste your API code here...",
                lines=8
            )

            logs_input = gr.Textbox(
                label="Error Logs",
                placeholder="Paste your error logs here...",
                lines=5
            )

            analyze_button = gr.Button(
                "Analyze Error",
                variant="primary"
            )

        with gr.Column():
            report_output = gr.Markdown(
                label="Debugging Report"
            )

    analyze_button.click(
        fn=analyze_error,
        inputs=[
            error_input,
            code_input,
            logs_input
        ],
        outputs=report_output
    )


if __name__ == "__main__":
    demo.launch(inbrowser=True)
