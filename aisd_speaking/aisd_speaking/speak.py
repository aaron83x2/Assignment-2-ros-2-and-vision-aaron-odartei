import io
from gtts import gTTS
from pydub import AudioSegment
from pydub.playback import play
from aisd_msgs.srv import Speak

import rclpy
from rclpy.node import Node

class SpeakService(Node):
        
        def __init__(self):
                super().__init__('speak_service')
                self.srv = self.create_service(Speak, 'speak',self.speak_callback)
                
        
        def speak_callback(self, request, response): # Request, and response as primary arguemnts for function
                with io.BytesIO() as f:  
                    gTTS(text=request.words, lang='en').write_to_fp(f) # Get request's words and write to file path 'f'
                    f.seek(0) # Current BytesIO position
                    song = AudioSegment.from_file(f, format="mp3") # Select 'song' to be used as an AudioSegment in the format of mp3 file    
                    song = song.set_frame_rate(48000).set_channels(2) # resample to 48 kHz stereo; the sound card rejects gTTS's 24 kHz mono
                    play(song) # Play chosen song 
                    response.response = "OK" # Respond with 'OK'
                    return response # return that response

def main(args=None):
        rclpy.init()
        speak_service = SpeakService()
        rclpy.spin(speak_service)
        speak_service.destroy_node()
        rclpy.shutdown()
        
if __name__ == '__main__':
    main()
        
