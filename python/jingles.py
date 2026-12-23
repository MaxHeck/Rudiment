import sounddevice as sd
from collections import deque
import numpy as np
import soundfile as sf
        



def record_jingle(filename: str, threshold = 0.001):
    '''
    record a new jingle!
    

    
    Parameters:
    filename - name for output file (be sure to include .wav at the end of the name)
    threshold - cut the recording based on silence and amplitude threshold so no extra empty space! play to start recording, stop to stop. Ensures beinign is not cut off by saving a "pre-roll" sinppet
    
    Outputs:
    file containing new jingle named to specification... by default goes to jingles folder in directory
    ensure jingels folder exists.
    '''
    rate = 48000
    block_size = 1024 # size of each sample considered ~ 20ms of audio
    silence_threshold = 0.20

    recording = []

    preroll = deque(maxlen = 5) # a list that cannot exceed the 5 most recently added elements. Maybe decrease length later
    trigger = False
    exit = False
    silence_samples = 0 # used below to track post trigger silence has not exceeded silence treshhold specified above.

    print("Play jingle to start recroding...")

    with sd.InputStream(rate, block_size, channels=1, dtype="float32") as stream:
        while (not exit):

            data, overflowed = stream.read(block_size)
            sample = data[:, 0].copy()
            rms = np.sqrt(np.mean(sample**2)) #calculate rms amplitude for triggering

            if not trigger: # ensures capture of begining audio that triggered main capture. 5 samples long ~100ms. once main capture triggered, it no longer updates and is added to the front of the final recording
                preroll.append(sample) # add each non triggered sample to the preroll.
                
                if rms > threshold: # check if trigger activated
                    trigger = True
                    recording.extend(preroll) # if trigger activated, first add each element (multiple samples in a list) to the recording
                    print("recording...")
            else:
                recording.append(sample) # add recorded sample section to final recording

                if rms < threshold: # update silence condition
                    silence_samples += len(sample)
                else: # reset silence condition if playing is continued
                    silence_samples = 0
                if silence_samples/rate >= silence_threshold:
                    print("silence detected, stopping...")
                    exit = True

    if not trigger:
        print("no playing detected.")

    audio = np.concatenate(recording) # converts 'recording' from a list of samples to one long sample
    
    sf.write("jingles/" + filename, audio, rate) # save to file in jingles folder
    print(f"Saved to jingles/{filename}")

    return audio

if __name__ == "__main__":
    record_jingle("Cmaj6#11-tuning-end.wav")



    