import sys
import os

current_dir = os.path.dirname(os.path.realpath(__file__))
baseApp_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
sys.path.insert(1, baseApp_dir)

import requests
from pathlib import Path
from aigen_common.openAI_config import text_to_speech_model
from enum import Enum

import openai


class Voice(Enum):
    ALLOY = "alloy"
    ECHO = "echo"
    FABLE = "fable"
    ONYX = "onyx"
    NOVA = "nova"
    SHIMMER = "shimmer"


def textToSpeech(text: str, output_file: str, voice: Voice = Voice.ALLOY):

    response = openai.audio.speech.create(
        model=text_to_speech_model, voice=voice.value, input=text
    )

    response.stream_to_file(output_file)

    return output_file
