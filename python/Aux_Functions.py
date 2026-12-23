def newline(n = 1):
    '''
    prints n new lines in cmd
    '''
    print(n*'\n')

def get_all_keys(accedentals):
    '''
    sharp, sharps, # ---> list of all 12 keys with sharp accedentals a to g#
    flat, flats, b ---> list of all 12 keys with flat accedentals a to ab
    all, both ---> dict of all 12 keys with sharps and flats (each note corresponds to a number staring with a = 1 a# = 2, bb = 2, ... , g# = 12, ab = 12

    '''
    req = accedentals.lower()
    if (req == ("all" or "both"))
        return {'a': 1, 'a#': 2, 'bb': 2, 'b': 3, 'c': 4, 'c#': 5, 'db': 5, 'd': 6, 'd#': 7, 'eb': 7, 'e': 8, 'f': 9, 'f#': 10, 'gb': 10, 'g': 11, 'g#': 12, 'ab': 12}
    if (req == ('sharp' or 'sharps' or '#')):
        return ['A', 'A#', 'B', 'C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#']
    if (req == ('flat' or 'flats' or 'b')):
        return ['A', 'Bb', 'B', 'C', 'Db', 'D', 'Eb', 'E', 'F', 'Gb', 'G', 'Ab']
    

def has_sharps(key):
    if key.lower() in ['d', 'e', 'g', 'a', 'b', 'c']:
        return True
    if key.lower() in ['f', 'gb', 'ab', 'bb', 'db', 'eb']:
        return False


def get_key(key): #ugggh but some keys have b#???? or cbb? beauces cant ahve more than two of same letter? wtf??? how.... wait no its fine... natural keys beside c have sharps and accidental root keys have flats!1
    '''

    Returns list of all the notes in the specified key starting on root
    
    '''
    root_number = get_all_keys('all')[key]

    if(has_sharps(key)):
        chromatic = get_all_keys('#')
        return chromatic[root_number - 1, root_number + 1]





