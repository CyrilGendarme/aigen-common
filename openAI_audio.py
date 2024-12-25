import sys
import os
import re
import openai
from pydub import AudioSegment
import tempfile
from enum import Enum


current_dir = os.path.dirname(os.path.realpath(__file__))
baseApp_dir = os.path.abspath(os.path.join(current_dir, os.pardir))
sys.path.insert(1, baseApp_dir)


# Assuming imports remain the same for necessary components.
from aigen_common.openAI_config import text_to_speech_model


class Voice(Enum):
    ALLOY = "alloy"
    ECHO = "echo"
    FABLE = "fable"
    ONYX = "onyx"
    NOVA = "nova"
    SHIMMER = "shimmer"


def textToSpeech(
    text: str,
    output_file: str,
    voice: Voice | str = "alloy",
    max_text_length: int = 4096,  # Max characters allowed by the API
    pause_duration_ms: int = 300,  # Duration of pause between chunks in milliseconds
) -> str:
    """
    Converts text to speech with the ability to handle large texts by splitting into chunks,
    processing each chunk, and concatenating the audio.

    Parameters:
        text (str): The input text to convert to speech.
        output_file (str): The path to save the generated audio file.
        voice (Voice): The voice to use for speech synthesis.
        max_text_length (int): Maximum number of characters allowed in a single API request.
        pause_duration_ms (int): Pause duration between audio chunks in milliseconds.

    Returns:
        str: The path to the final generated audio file.
    """
    if len(text) <= max_text_length:
        # Text fits within the limit, call API directly
        if isinstance(voice, Voice):
            with openai.audio.speech.with_streaming_response.create(
                model=text_to_speech_model, voice=voice.value, input=text
            ) as response:
                response.stream_to_file(output_file)
        else:
            with openai.audio.speech.with_streaming_response.create(
                model=text_to_speech_model, voice=voice, input=text
            ) as response:
                response.stream_to_file(output_file)
        return output_file

    # For longer text, handle chunking and audio merging

    # Temporary directory for intermediate audio files
    with tempfile.TemporaryDirectory() as temp_dir:
        # Step 1: Split the text into sentences using a regular expression
        sentence_endings = (
            r"(?<!\w\.\w.)(?<=\.|\?|\!)\s"  # Regex for sentence delimiters (., ?, !)
        )
        sentences = re.split(sentence_endings, text)

        chunks = []
        current_chunk = ""

        for sentence in sentences:
            # Check if adding this sentence exceeds the max limit
            if len(current_chunk) + len(sentence) + 1 > max_text_length:
                if current_chunk:
                    chunks.append(current_chunk.strip())
                current_chunk = sentence
            else:
                # Add sentence to current chunk
                current_chunk += " " + sentence

        if current_chunk:
            chunks.append(current_chunk.strip())

        # Step 2: Generate audio for each chunk and save results
        audio_segments = []
        for idx, chunk in enumerate(chunks):
            temp_audio_path = os.path.join(temp_dir, f"chunk_{idx}.mp3")

            # Generate TTS for the chunk
            if isinstance(voice, Voice):
                with openai.audio.speech.with_streaming_response.create(
                    model=text_to_speech_model, voice=voice.value, input=text
                ) as response:
                    response.stream_to_file(temp_audio_path)
            else:
                with openai.audio.speech.with_streaming_response.create(
                    model=text_to_speech_model, voice=voice, input=text
                ) as response:
                    response.stream_to_file(temp_audio_path)

            # Load the resulting audio segment
            audio_segments.append(AudioSegment.from_file(temp_audio_path))

        # Step 3: Combine audio chunks with a natural pause
        combined_audio = audio_segments[0]
        for segment in audio_segments[1:]:
            combined_audio += AudioSegment.silent(duration=pause_duration_ms) + segment

        # Step 4: Save the final combined audio to the specified output file
        combined_audio.export(output_file, format="mp3")

    return output_file


if __name__ == "__main__":
    # response = client.audio.speech.create(
    with openai.audio.speech.with_streaming_response.create(
        model="tts-1",
        voice="onyx",
        input="Hello world! This is a streaming test.",
    ) as response:
        response.stream_to_file("C:\\Users\\User\\Desktop\\temp3\\output.mp3")
