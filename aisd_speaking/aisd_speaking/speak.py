import io
from gtts import gTTS
from pydub import AudioSegment
from pydub.playback import play
from aisd_msgs.srv import Speak

import rclpy
from rclpy.node import Node


def speak_callback(self, request, response): # Request, and response as primary arguemnts for function
        with io.BytesIO() as f: 
            gTTS(text=request.words, lang='en').write_to_fp(f) # Get request's words and write to file path 'f'
            f.seek(0) # Current BytesIO position
            song = AudioSegment.from_file(f, format="mp3") # Select 'song' to be used as an AudioSegment in the format of mp3 file 
            play(song) # Play chosen song
            response.response = "OK" # Respond with 'OK'
            return response # return that response
