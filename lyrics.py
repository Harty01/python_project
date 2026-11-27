def word_freq(song):
    song=song.lower()
    words=song.split()
    freq={}
    
    for word in words:
        if word not in freq:
            freq[word]=1
            
        else:
            freq[word]+=1
    return(freq)
"""word_freq("i am afine girl with a deep dimple and i can not kill myself because life is a a too short")"""
def read_song(filename):
    with open (filename, "r") as file:
        song= file.read()
        print("song sucessfully return")
        return song
        
song=read_song("original_song_lyrics1.txt")
"""print(song)"""
freq=word_freq(song)
type(freq)
def highest_freq(song):
    words=[]
    highest=max(song.values())
    print(highest)
    for word in song:
        if freq[word]==highest:
            words.append(word)
    return(words,highest)
highest_freq(freq)  
def next_highest(word,atleast):
    next_word=[]
    
    """print(word,frequency)"""
    while True:
        text,frequency = highest_freq(freq)
        if frequency <= atleast:
            break
        next_word.append((text,frequency))
        for word in text:
            del(freq[word])
    print (freq)
    print("==================") 
    print(next_word)     
next_highest(freq,3)


