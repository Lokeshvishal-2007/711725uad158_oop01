class Playlist:
    def __init__(self, name):
        self.name = name
        self._songs = []

    # Add a song
    def add(self, song):
        self._songs.append(song)

    # Get number of songs
    def __len__(self):
        return len(self._songs)

    # Access songs using index or slice
    def __getitem__(self, index):
        return self._songs[index]

    # Check whether a song exists
    def __contains__(self, song):
        return song in self._songs

    # Support for loops
    def __iter__(self):
        return iter(self._songs)

    # Object representation
    def __repr__(self):
        return f"Playlist('{self.name}', {len(self)} songs)"


p = Playlist("Chill")

for song in ["Kesariya", "Ilahi", "Kun Faya Kun"]:
    p.add(song)

print(p)
print(len(p), p[0], p[-1])
print(p[1:])
print("Ilahi" in p, "Believer" in p)

for song in p:
    print("-", song)