import sounddevice as sd
import numpy as np
import time

rate = 48000
duration = 3
frames = int(rate*duration)
A = 0.5

t = np.linspace(0, duration, frames)


Recording = sd.rec(int(duration * rate), samplerate=rate, channels=1, dtype='float32')

sd.wait() #wait for rec/play etc to be finished

print(sd.query_devices()) # lists all sound input/output devices. > gives default input, < default output. 











