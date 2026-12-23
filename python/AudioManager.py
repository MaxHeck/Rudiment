import numpy as np
import sounddevice as sd
import soundfile as sf
from queue import SimpleQueue, Empty
import time
from threading import Event


class AudioManager:
    '''
    This class allows a constant audio stream to be active with a silent background 'hum' being played so audio drivers are always active. This was 
    necesarry to avoid a fade-in issue I was encountering (when a file was played the audio drives had a fade in triggered by a signal amplitude 
    threshold. caused a latency effect when playing jingles.)


    '''

    def __init__(self, rate=48000):
        self.rate = rate
        self.queue = SimpleQueue() # a queue to add requested files to interupt 'active hum'

        self.current_jingle = None # for case management stores audio file of requested jingle
        self.position = 0 # current sample index within requested jingle


        self.finished_event = None # event to indicate when jingle has finished playing. embeded inside each queued snippet via tuple 2nd element

        self.stream = sd.OutputStream(
            samplerate=self.rate,
            channels=1,
            dtype="float32",
            latency="low",
            callback=self.callback
        ) # create the continous output stream. callback parameter takes a user defined function (see below) and calls it whenever it needs more audio

    def callback(self, outdata, frames, time_info, status): # all these parameters are automatically define by sounddevice OutputStream when it calls the callback function. outdata is the array to be filled with new data, and frames is the number of samples requested for the specific call.
#because this function in only called from within this class, it operates on a seperate thread from main, thus it can keep running while the main thread is waiting for the finished even to be set. 

        t = (np.arange(frames)) / self.rate # create time array for activation signal generation. divideed by rate to convert to seconds.
        outdata[:, 0] = 0.0003 * np.sin(2 * np.pi * 220 * t) # fill outdata with quiet noise activation sin wave. tiny amplitude, low freq -> inaudible but triggers audio drivers so no onset fade in when audio is detected. added for the whole outdata array, the jingle data will be mixed ontop of it.

        offset = 0  # tracks position in outdata array

        while offset < frames: # while outdata is not full

            if self.current_jingle is None: # if no jingle is being played
                try:
                    self.current_jingle, self.finished_event = self.queue.get_nowait() # unpacks latest queued tuple
                    self.position = 0
                except Empty: # if queue empty get_nowait raises Empty callback returns activation noise 
                    break

            n = min( frames - offset, len(self.current_jingle) - self.position
            ) # these are the two factors determining how many jingle samples are to be added to the outdata. 1. how much space remaining in outdata, 2. how many samples left in jingle. n becomes the smaller of the two (limiting factor)
            outdata[offset:offset+n, 0] += self.current_jingle[self.position:self.position+n] # based on limiting factor,  corresponding portion of active jingle to outdata essentially mixing the jingle data on top of the activation noise

            self.position += n #update current jingle position
            offset += n # update position in oudata

            if self.position >= len(self.current_jingle): # detect when jingle has finished
                self.current_jingle = None #update... jingle no longer active
                self.finished_event.set() # activates finished event on thread to signal jingle over ALLOWS main thread to continue!
                self.finished_event = None # resent event rracker

    def start(self): #must call this first to start stream before using any other method! also opens a new thread that allows outputstream to keep flowing when main is blocked by event wait()
        self.stream.start()
        time.sleep(1.5) # allows driver fade-in activation threshold to be triggered before anything plays.

    def play_jingle(self, filename, wait = False):
        audio, r= sf.read(filename, dtype="float32") # store jingle audio data, sample rate
        
        if (r != self.rate): #ensure safe sample rate
            raise ValueError("File's sample rate doesn't match plackback rate!")
        if audio.ndim != 1: # ensure mono recording
            raise ValueError("This version expects mono jingles")

        finished = Event() 
        self.queue.put((audio, finished)) # put the jingle onto the queue along with the event to track if jingle is finsihed
        if wait:
            finished.wait() # sets wait state on the main thread (the thread that called it as this function is called by main)-- stop executing main thread until .set() is called (above when jingle over is detected in callback) ! (main thread is the main processes of the script of which this is being called from)  so only the seperate callback thread ...

            time.sleep(self.stream.latency) # again called by main thread so blocks main thread for breif latency to allow queue buffer to fully clear.


    def stop(self): # ends audio processing and reliquishes all resuouces being used
        self.stream.stop()
        self.stream.close()