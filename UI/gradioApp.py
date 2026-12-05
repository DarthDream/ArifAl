import gradio
from services.geminiService import GeminiService


class GradioApp:

    def __init__(self):
        self.ai = GeminiService()

    def chat(self, message, history):

        if not message.strip():
            return history or [], ""

        history = history or []

        try:
            response = self.ai.askAI(message)

        except Exception as e:
            response = f"Error: {e}"

        history.append({
            "role": "user",
            "content": message
        })

        history.append({
            "role": "assistant",
            "content": response
        })

        return history, ""

    def clearChat(self):
        return [], ""

    def launch(self):

        css = """
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

        * {
            font-family: 'Inter', sans-serif !important;
        }

        body, .gradio-container {
            background:
                radial-gradient(circle at 80% 0%, #24205a 0%, transparent 35%),
                #090b14 !important;
            color: #f5f5ff !important;
        }

        .gradio-container {
            max-width: 1250px !important;
            margin: auto !important;
        }

        .main-card {
            background: rgba(20, 22, 40, 0.88);
            border: 1px solid rgba(139, 92, 246, 0.2);
            border-radius: 22px;
            padding: 25px;
            box-shadow: 0 15px 50px rgba(0,0,0,0.3);
        }

        .header {
            text-align: center;
            padding: 25px 10px;
        }

        .header h1 {
            font-size: 38px !important;
            font-weight: 800 !important;
            background: linear-gradient(90deg, #a78bfa, #60a5fa);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .subtitle {
            color: #9298b5 !important;
            text-align: center;
            font-size: 14px;
        }

        .chatbot {
            border: 1px solid #292c48 !important;
            border-radius: 18px !important;
            background: #111426 !important;
        }

        .textbox textarea {
            background: #171a30 !important;
            color: white !important;
            border: 1px solid #343657 !important;
            border-radius: 14px !important;
            padding: 15px !important;
        }

        .textbox textarea:focus {
            border-color: #8b5cf6 !important;
            box-shadow: 0 0 0 2px rgba(139,92,246,0.15);
        }

        button {
            border-radius: 12px !important;
            font-weight: 600 !important;
            transition: 0.2s !important;
        }

        button.primary {
            background: linear-gradient(135deg, #7c3aed, #4f46e5) !important;
            border: none !important;
            color: white !important;
        }

        button.primary:hover {
            filter: brightness(1.15);
            transform: translateY(-2px);
        }

        button.secondary {
            background: #20233d !important;
            border: 1px solid #343657 !important;
            color: #c4b5fd !important;
        }

        .footer {
            text-align: center;
            color: #656b89;
            font-size: 12px;
            padding-top: 15px;
        }
        """

        with gradio.Blocks(
            title="Darth Dream AI",
            theme=gradio.themes.Base(
                primary_hue="violet",
                secondary_hue="indigo",
                neutral_hue="slate"
            ),
            css=css
        ) as demo:

            with gradio.Column(elem_classes="main-card"):

                with gradio.Column(elem_classes="header"):

                    gradio.Markdown("# ✦ Darth Dream AI")

                    gradio.Markdown(
                        "Your intelligent AI assistant. Ask anything, explore everything.",
                        elem_classes="subtitle"
                    )

                chatbot = gradio.Chatbot(
                    label="AI CONVERSATION",
                    height=480,
                    show_label=True,
                    type="messages",
                    elem_classes="chatbot"
                )

                with gradio.Row():

                    message = gradio.Textbox(
                        placeholder="✦ Type your message here...",
                        lines=2,
                        show_label=False,
                        scale=8,
                        elem_classes="textbox"
                    )

                    sendButton = gradio.Button(
                        "➤ Send",
                        variant="primary",
                        scale=1
                    )

                with gradio.Row():

                    clearButton = gradio.Button(
                        "✕ Clear Conversation",
                        variant="secondary"
                    )

                    exitButton = gradio.Button(
                        "⏻ Exit",
                        variant="stop"
                    )

                gradio.Markdown(
                    "POWERED BY GEMINI AI  •  DARTH DREAM",
                    elem_classes="footer"
                )

                message.submit(
                    fn=self.chat,
                    inputs=[message, chatbot],
                    outputs=[chatbot, message]
                )

                sendButton.click(
                    fn=self.chat,
                    inputs=[message, chatbot],
                    outputs=[chatbot, message]
                )

                clearButton.click(
                    fn=self.clearChat,
                    inputs=[],
                    outputs=[chatbot, message]
                )

                def exitApp():
                    demo.close()

                exitButton.click(
                    fn=exitApp,
                    inputs=[],
                    outputs=[]
                )

        demo.launch()