class Scale:
    def __init__(self, root = 'A', quality = 'Major', accidentals = 'b'):
        '''
        Parameters:
        root - root note of scale ex Db
        quality - Major, Minor, specified mode, etc.
        accidentals - 'b' - flats, '#', sharps
        '''
        self.root = root
        self.quality = quality
        self.accidentals = accidentals
    def chromatic(self):
        A_chromatic_b = ['A', 'Bb', 'B', 'C', 'Db', 'D', 'Eb', 'E', 'F', 'Gb', 'G', 'Ab']
        A_chromatic_s = ['A', 'A#', 'B', 'C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#']
        if self.root == 'A':
            if self.accidentals == 'b':
                return A_chromatic_b
            elif self.accidentals == '#':
                return A_chromatic_s
    def accidental_type(self):
        if self.accidentals == "b":
            return "b"
        if self.accidentals == "#":
            return "#"
            

        
            

    
