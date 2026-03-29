import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write

recording = []
is_recording = False

def start_recording(fs=16000):
    global recording, is_recording
    recording = []
    is_recording = True

    def callback(indata, frames, time, status):
        if is_recording:
            recording.append(indata.copy())

    stream = sd.InputStream(callback=callback, samplerate=fs, channels=1)
    stream.start()
    return stream

def stop_recording(stream, filename="recorded.wav", fs=16000):
    global is_recording
    is_recording = False

    stream.stop()
    stream.close()

    audio = np.concatenate(recording, axis=0)
    write(filename, fs, audio)

    return filename