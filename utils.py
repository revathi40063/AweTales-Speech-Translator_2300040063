import librosa

def preprocess_audio(input_path, output_path="processed.wav"):
    y, sr = librosa.load(input_path, sr=16000)
    librosa.output.write_wav(output_path, y, sr)
    return output_path