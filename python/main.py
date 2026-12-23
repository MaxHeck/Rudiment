import sounddevice as sd
import numpy as np
import time
from scale import Scale
import aubio
import soundfile as sf
from AudioManager import AudioManager

'''
Things to keep standard:
sample rate: 48000
input and output device!
'''

rate = 48000
A4 = 440

def get_note(frequency: float, accidentals: str = 'b'): 
    '''
    Parameters:
    frequency: input frequency of which you want to determine the curresponding note.
    accidentals: 'b' if you want accidentals in terms of flats, 's' if you want in terms of sharps

    returns:
    A note in the western scale 
    ''' 
    ref_freq = A4 = 440
    notes = Scale(accidentals = accidentals).chromatic() # get chromatic scale from scale class NOTE: do I need to rename accidentals for this fctn/the class (I prob should...)
    i = int(np.round(12*np.log2((frequency/ref_freq)))) % 12 # get semitone offset of note relatice to A440 (A4) %12 ensures all ocataves are accounted for

    return notes[i]



def tuner(audio):
    rate = 48000
    hop_size = 750 # length of blocks the YIN uses to compare
    buffer_size = 3000 # length of sample YIN compares over
    print("---------TUNER---------")
    print("Play 'C' when you are done tuning!")
    print("E2:  82.4 Hz")
    print("A2: 110.0 Hz")
    print("D3: 146.8 Hz")
    print("G3: 196.0 Hz")
    print("B3: 246.9 Hz")
    print("E4: 329.6 Hz")

    detector = aubio.pitch("yin", buffer_size, hop_size, rate)
    detector.set_unit("Hz")


    with sd.InputStream(samplerate=rate, channels=1, blocksize=hop_size, dtype="float32") as stream:
        exit = False
        while(not exit):
            data, overflowed = stream.read(hop_size) #gets the newest block of length hop_size to be added 
            if overflowed: print("Audio input overflow!") #TODO: Remove if not an issue. incase YIN fails to keep up with processing time, it may reject new blocks and overflow
            samples = np.ascontiguousarray(data[:, 0]) #turn 2D array into 1D, ensures it is stored contiguously as apparently somtimes it can be scattered.

            frequency = float(detector(samples)[0]) #call the aubio YIN detector, adding on the new block stored in sample and returning the detected frequency (discarding other elements in the returned array)

            if np.max(np.abs(samples)) > 0.005 and frequency > 40: # sets threshhold for the minimum amplitude and frequency to update reading with.
                print(f"\rFrequency: {frequency:.1f} Hz", end="") # update reading to one decimal on a single line.

                octaves=130.81*np.array([1,2,4, 8])
                for freq in octaves:                  
                    if abs(1200 * np.log2(frequency / freq)) <= 25: #if user plays and octave of C (within 25 cents) the tuner auto exits TODO: make it so the user ahs to play it for a significant timer period to avoid erronius exits.
                        print("\nExiting Tuner")
                        exit = True

    audio.play_jingle("jingles/Cmaj6#11-tuning-end.wav", wait = True)# if user plays C to exit, use audio manager to play C6#11 jingle behind to conclude tuning and segwae into next page. 
    

        

if __name__ == "__main__":
    #issue -- system driver seems to have a fade in threshold where it take a second for it to fade in once it detects a singal... so when file is played it doesn't come in instantly and it fades in, doesnt sound satisfying :()
    print("Starting Rudiment...")

    audio = AudioManager()
    audio.start()
    print("loading Tuner...") #not really, I just like the way it feels to have a startup sequence ;) NOTE reorganize this...
    audio.play_jingle("jingles/Emaj#11intro.wav", wait=True)

    tuner(audio)










# TODO: make default device choice interface. ?? ensure all functions useing same devices!!!!  
# TODO: Tuner -- (add accompanyment to guide player to correct tone. add 'exit' patter F-A-C) also exit chord matching patern! NOTE DOnE