import numpy as np
import sounddevice as sd
import matplotlib.pyplot as plt
import time
from scipy.fftpack import fft

def record_test(duration):
    '''
    records and plays backa recording of length 'duration' and plays it back, produces a graph of waveform and spectrum, returns the recording
    '''

    # constants
    rate = 48000
    frames = int(rate*duration)


    #capture recording
    print("recording audio")
    recording = sd.rec(int(duration * rate), samplerate=rate, channels=1, dtype='float32')[:, 0]
    sd.wait()
    print("finished recoring")

    #playback
    print("playing back")
    sd.play(recording, rate, device = 5)
    sd.wait()
    print("finished playback")
    
    #plot waveform and spectrum
    t = np.linspace(start=0, stop = duration, num = rate*duration)

    spectrum = np.abs(np.fft.rfft(recording))
    x = np.fft.rfftfreq(len(recording), 1/rate)


    fig, ax = plt.subplots(1, 2)
    ax[0].plot(t, recording) 
    ax[0].set_title("waveform")

    ax[1].plot(x, spectrum) 
    ax[1].set_title("spectrum")
    ax[1].set_xlim(0, 4000)

    plt.show()

    return recording



def plot_recording(recording):
    
    t = np.linspace()
    plt.plot(recording)
    plt.show()


if __name__ == "__main__":
    #print(sd.query_devices())
    rec = record_test(3)





