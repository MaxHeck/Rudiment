import sounddevice as sd
import soundfile as sf
import numpy as np

audio, rate = sf.read(r"jingles\Cmaj6-#11.wav", dtype="float32")

if audio.ndim == 1:
    audio = audio[:, np.newaxis]

silence = np.zeros((rate, audio.shape[1]), dtype="float32")

with sd.OutputStream(samplerate=rate,
                     channels=audio.shape[1],
                     dtype="float32",
                     latency="low") as stream:

    for i in range(3):
        print(f"Playback {i+1}")
        stream.write(audio)
        stream.write(silence)
        