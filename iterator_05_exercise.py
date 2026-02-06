"""
ITERATOR PATTERN - Practice Exercise

Try to solve this exercise yourself before looking at the solution!

SCENARIO:
You're building a music streaming service. You need to implement
a Playlist class that can iterate through songs in different ways:
- Sequential (normal order)
- Shuffle (random order)
- Repeat (loops forever)
- Filtered (by genre, artist, etc.)

REQUIREMENTS:
1. Create a Song class to represent songs
2. Create a Playlist class that stores songs
3. Implement multiple iterator types for different playback modes
4. Allow filtering songs while iterating

Run this file to see the expected output!
"""

import random


# ============================================================
# DOMAIN MODEL
# ============================================================

class Song:
    """
    TODO: Implement Song class

    Hints:
    - Should have title, artist, genre, duration
    - Should have a readable string representation
    """
    def __init__(self, title, artist, genre, duration):
        self.title = title
        self.artist = artist
        self.genre = genre
        self.duration = duration  # in seconds

    def __str__(self):
        mins = self.duration // 60
        secs = self.duration % 60
        return f'"{self.title}" by {self.artist} [{self.genre}] ({mins}:{secs:02d})'

    def __repr__(self):
        return f"Song('{self.title}', '{self.artist}', '{self.genre}', {self.duration})"


# ============================================================
# COLLECTION
# ============================================================

class Playlist:
    """
    TODO: Implement Playlist class

    Hints:
    - Store songs in a list
    - Provide methods to add songs
    - Implement __iter__() for default iteration
    - Provide methods for different iteration modes
    """
    def __init__(self, name):
        self.name = name
        self._songs = []

    def add_song(self, song):
        """Add a song to the playlist"""
        self._songs.append(song)

    def __len__(self):
        return len(self._songs)

    def __iter__(self):
        """Default iterator: sequential"""
        return SequentialIterator(self._songs)

    def shuffle_mode(self):
        """Return shuffle iterator"""
        return ShuffleIterator(self._songs)

    def repeat_mode(self, times=None):
        """Return repeat iterator"""
        return RepeatIterator(self._songs, times)

    def filter_by_genre(self, genre):
        """Return iterator filtered by genre"""
        return FilteredIterator(self._songs, lambda song: song.genre == genre)

    def filter_by_artist(self, artist):
        """Return iterator filtered by artist"""
        return FilteredIterator(self._songs, lambda song: song.artist == artist)

    def get_total_duration(self):
        """Calculate total playlist duration"""
        return sum(song.duration for song in self._songs)


# ============================================================
# ITERATORS
# ============================================================

class SequentialIterator:
    """
    TODO: Implement sequential iterator

    Hints:
    - Iterate through songs in order
    - Keep track of current position
    - Raise StopIteration when done
    """
    def __init__(self, songs):
        self._songs = songs
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index >= len(self._songs):
            raise StopIteration

        song = self._songs[self._index]
        self._index += 1
        return song


class ShuffleIterator:
    """
    TODO: Implement shuffle iterator

    Hints:
    - Create a shuffled copy of songs
    - Don't modify the original list
    - Use random.shuffle()
    """
    def __init__(self, songs):
        self._songs = songs.copy()
        random.shuffle(self._songs)
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index >= len(self._songs):
            raise StopIteration

        song = self._songs[self._index]
        self._index += 1
        return song


class RepeatIterator:
    """
    TODO: Implement repeat iterator

    Hints:
    - Loop through songs multiple times (or infinite if times=None)
    - Reset position when reaching the end
    - Keep track of how many times repeated
    """
    def __init__(self, songs, times=None):
        self._songs = songs
        self._times = times  # None = infinite
        self._current_repeat = 0
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if not self._songs:
            raise StopIteration

        # Check if we've repeated enough times
        if self._times is not None and self._current_repeat >= self._times:
            raise StopIteration

        # Get current song
        song = self._songs[self._index]
        self._index += 1

        # Reset if at end
        if self._index >= len(self._songs):
            self._index = 0
            self._current_repeat += 1

            # Check again after increment
            if self._times is not None and self._current_repeat >= self._times:
                raise StopIteration

        return song


class FilteredIterator:
    """
    TODO: Implement filtered iterator

    Hints:
    - Only return songs that match the filter predicate
    - Skip songs that don't match
    - Use a predicate function (lambda)
    """
    def __init__(self, songs, predicate):
        self._songs = songs
        self._predicate = predicate
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        while self._index < len(self._songs):
            song = self._songs[self._index]
            self._index += 1

            if self._predicate(song):
                return song

        raise StopIteration


# ============================================================
# CLIENT CODE (Don't modify)
# ============================================================

class MusicPlayer:
    """Music player that uses iterators"""
    def __init__(self):
        self.current_song = None

    def play(self, iterator, max_songs=None):
        """Play songs from an iterator"""
        count = 0
        for song in iterator:
            count += 1
            print(f"  🎵 Now playing: {song}")

            if max_songs and count >= max_songs:
                print(f"  ⏸️  Stopped after {max_songs} songs")
                break


# ============================================================
# TEST YOUR SOLUTION
# ============================================================

if __name__ == "__main__":
    print("="*70)
    print("      Iterator Pattern - Music Streaming Service")
    print("="*70)

    # Create a playlist
    playlist = Playlist("My Favorites")

    # Add songs
    songs_data = [
        ("Bohemian Rhapsody", "Queen", "Rock", 354),
        ("Imagine", "John Lennon", "Pop", 183),
        ("Stairway to Heaven", "Led Zeppelin", "Rock", 482),
        ("Hotel California", "Eagles", "Rock", 391),
        ("Billie Jean", "Michael Jackson", "Pop", 294),
        ("Smells Like Teen Spirit", "Nirvana", "Rock", 301),
        ("Shape of You", "Ed Sheeran", "Pop", 233),
        ("Rolling in the Deep", "Adele", "Pop", 228),
        ("Sweet Child O' Mine", "Guns N' Roses", "Rock", 356),
        ("Wonderwall", "Oasis", "Rock", 258),
    ]

    for title, artist, genre, duration in songs_data:
        playlist.add_song(Song(title, artist, genre, duration))

    # Display playlist info
    total_duration = playlist.get_total_duration()
    mins = total_duration // 60
    secs = total_duration % 60

    print(f"\n📀 Playlist: '{playlist.name}'")
    print(f"   Songs: {len(playlist)}")
    print(f"   Total duration: {mins}:{secs:02d}")

    # Test 1: Sequential playback
    print("\n" + "="*70)
    print("TEST 1: Sequential Playback (Normal Order)")
    print("="*70)
    player = MusicPlayer()
    player.play(playlist)

    # Test 2: Shuffle mode
    print("\n" + "="*70)
    print("TEST 2: Shuffle Mode")
    print("="*70)
    player.play(playlist.shuffle_mode())

    # Test 3: Repeat mode (3 times, but limit output)
    print("\n" + "="*70)
    print("TEST 3: Repeat Mode (showing first 15 songs of 3 loops)")
    print("="*70)
    player.play(playlist.repeat_mode(times=3), max_songs=15)

    # Test 4: Filter by genre (Rock)
    print("\n" + "="*70)
    print("TEST 4: Filter by Genre (Rock only)")
    print("="*70)
    player.play(playlist.filter_by_genre("Rock"))

    # Test 5: Filter by genre (Pop)
    print("\n" + "="*70)
    print("TEST 5: Filter by Genre (Pop only)")
    print("="*70)
    player.play(playlist.filter_by_genre("Pop"))

    # Test 6: Filter by artist
    print("\n" + "="*70)
    print("TEST 6: Filter by Artist (Queen)")
    print("="*70)
    player.play(playlist.filter_by_artist("Queen"))

    # Test 7: Multiple independent iterators
    print("\n" + "="*70)
    print("TEST 7: Multiple Independent Iterators")
    print("="*70)
    print("\nIterator 1 (sequential):")
    iter1 = iter(playlist)
    print(f"  First: {next(iter1).title}")
    print(f"  Second: {next(iter1).title}")

    print("\nIterator 2 (sequential):")
    iter2 = iter(playlist)
    print(f"  First: {next(iter2).title}")
    print(f"  Second: {next(iter2).title}")

    print("\n✓ Each iterator maintains its own position!")

    # Test 8: Combining iterations
    print("\n" + "="*70)
    print("TEST 8: Chaining Operations")
    print("="*70)
    print("Rock songs in shuffle mode:")
    rock_songs = list(playlist.filter_by_genre("Rock"))
    print(f"Found {len(rock_songs)} rock songs\n")
    # Create temp playlist and shuffle
    temp_playlist = Playlist("Rock Shuffle")
    for song in rock_songs:
        temp_playlist.add_song(song)
    player.play(temp_playlist.shuffle_mode())

    # Summary
    print("\n" + "="*70)
    print("KEY LEARNING POINTS:")
    print("="*70)
    print("""
1. ITERATOR PATTERN BENEFITS:
   ✓ Separate iteration logic from collection
   ✓ Multiple iteration modes (sequential, shuffle, repeat)
   ✓ Filtered iteration without modifying collection
   ✓ Multiple independent iterators

2. DIFFERENT ITERATOR TYPES:
   ✓ SequentialIterator: normal order
   ✓ ShuffleIterator: random order
   ✓ RepeatIterator: loop n times (or infinite)
   ✓ FilteredIterator: only matching items

3. ENCAPSULATION:
   ✓ Playlist internals hidden
   ✓ Can change internal storage without affecting iterators
   ✓ Client code remains simple

4. SINGLE RESPONSIBILITY:
   ✓ Playlist: store songs
   ✓ Iterators: traverse songs
   ✓ Player: play songs
   ✓ Each class has one job

5. REAL-WORLD APPLICATIONS:
   ✓ Music players (Spotify, Apple Music)
   ✓ Video players (Netflix, YouTube)
   ✓ Photo galleries (shuffle, slideshow)
   ✓ Any collection with multiple view modes
""")

    print("\n" + "="*70)
    print("🎯 Challenge:")
    print("="*70)
    print("""
Add these iterator types:

1. ReverseIterator:
   - Play playlist in reverse order

2. AlternatingIterator:
   - Alternate between two playlists

3. WeightedShuffleIterator:
   - Shuffle but prefer recently added songs

4. SmartShuffleIterator:
   - Shuffle but avoid same artist twice in a row
""")
