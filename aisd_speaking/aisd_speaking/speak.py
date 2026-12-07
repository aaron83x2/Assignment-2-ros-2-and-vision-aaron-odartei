import io
from gtts import gTTS
from pydub import AudioSegment
from pydub.playback import play
from aisd_msgs.srv import Speak

import rclpy
from rclpy.node import Node


def speak_callback(self, request, response):
        with io.BytesIO() as f:
            gTTS(text=request.words, lang='en').write_to_fp(f)
            f.seek(0)
            song = AudioSegment.from_file(f, format="mp3")
            play(song)
            response.response = "OK"
            return response
