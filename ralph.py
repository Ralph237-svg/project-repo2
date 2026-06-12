# Song Class Definition
class Song:
    def __init__(self, title, artist, duration):
        self.title = title
        self.artist = artist
        self.duration = duration
        self.play_count = 0  # default value

    # Method to play a song
    def play(self):
        self.play_count += 1
        print(f"Now playing: {self.title}")

    # Method to pause a song
    def pause(self):
        print(f"{self.title} is paused.")

    # Method to display song details
    def displayDetails(self):
        return (f"Title: {self.title}\n"
                f"Artist: {self.artist}\n"
                f"Duration: {self.duration} seconds\n"
                f"Play Count: {self.play_count}")


# Test Program

# First Song Object
song1 = Song("With You", "Davido", 140)

# Second Song Object
song2 = Song("Calm Down", "Rema", 230)

# Execute methods for song1
song1.play()
song1.play()
song1.pause()
print(song1.displayDetails())

print("\n-------------------\n")

# Execute methods for song2
song2.play()
song2.pause()
print(song2.displayDetails())
