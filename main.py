# Coraenne Daemiel B. Evangelista

from Quiambao import Song
from Acosta import Playlist


playlist = Playlist()

while True:
    action = input("\nAction (add, get, get all, remove, exit): ").strip().lower()

    if action == "add":
        title = input("Title: ")
        artist = input("Artist: ")
        album = input("Album: ")
        genre = input("Genre: ")
        language = input("Language: ")
        duration = input("Duration: ")
        song = Song(title, artist, album, genre, language, duration)
        playlist.add(song)
        print("Song added.")

    elif action == "get":
        song = playlist.getByTitle(input("Title: "))
        if song:
            print(f"Title: {song.title}, Artist: {song.artist}, Album: {song.album}, Genre: {song.genre}, Language: {song.language}, Duration: {song.duration}")
        else:
            print("Song not found.")

    elif action == "get all":
        for song in playlist.getAll():
            print(song)

    elif action == "remove":
        if playlist.removeByTitle(input("Title: ")):
            print("Song removed.")
        else:
            print("Song not found.")

    elif action == "exit":
        break

    else:
        print("Invalid action.")
