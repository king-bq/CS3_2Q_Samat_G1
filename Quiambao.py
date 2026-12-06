#Quiambao, King Berlin M.

class Song:
    
    def __init__(self, title, artist, album, genre, language, duration):
        self.title = title
        self.artist = artist
        self.album = album
        self.genre = genre
        self.language = language
        self.duration = duration
        
    def __str__(self):
        return self.title + "-" + self.artist + f"({self.genre})"
