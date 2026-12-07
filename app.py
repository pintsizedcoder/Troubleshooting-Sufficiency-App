import os
from pathlib import Path

import gradio as gr
import joblib

from model import predict_question

EXAMPLES = [
    ['Outlook keeps asking for a password', 'Outlook keeps asking for my password. Can someone help?'],
    ['No audio when exporting a narrated presentation', 'In PowerPoint on Windows 11, narration plays in the slide show but is silent in the exported MP4. I re-recorded slide 1 and exported again with recorded timings and narrations enabled. The MP4 is still silent in two players.'],
    ['Wi-Fi disconnects after sleep', 'My Windows 11 laptop loses Wi-Fi every time I wake it from sleep. Other devices stay connected. Toggling airplane mode restores Wi-Fi until the next sleep. Restarting the router did not help.'],
]


def build_app(model):
    def check(title, question):
        try:
            return predict_question(model, title, question)
        except ValueError as error:
            raise gr.Error(str(error)) from error

    return gr.Interface(
        fn=check,
        inputs=[
            gr.Textbox(label='Title (optional)'),
            gr.Textbox(label='Tech support question', lines=6),
        ],
        outputs=[
            gr.Textbox(label='Prediction'),
            gr.Textbox(label='Model score for insufficient information'),
        ],
        examples=EXAMPLES,
        title='Can I start troubleshooting?',
        description=(
            'Check whether a tech support question includes enough detail to start troubleshooting. '
            'A model score of 45% or higher produces “Insufficient information.” '
            'The score is a model estimate.'
        ),
        submit_btn='Check question',
        api_name='check_question',
    )


if __name__ == '__main__':
    model = joblib.load(Path(__file__).with_name('run5.joblib'))
    build_app(model).launch(
        server_name=os.getenv('GRADIO_SERVER_NAME', '127.0.0.1'),
        server_port=int(os.getenv('PORT', '7860')),
    )
