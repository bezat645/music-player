

class Song:
    """Data model for a song."""
    def __init__(self, song_id, title, artist, album, duration):
        if not isinstance(duration, int) or duration <= 0:
            raise ValueError(f"Invalid duration for '{title}': must be a positive integer.")
        self.song_id = song_id
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration

    def __repr__(self):
        return f"{self.title} ({self.duration}s)"

# --- Node Classes ---

class SinglyNode:
    def __init__(self, song):
        self.song = song
        self.next = None

class DoublyNode:
    def __init__(self, song):
        self.song = song
        self.next = None
        self.prev = None

class CircularNode:
    def __init__(self, song):
        self.song = song
        self.next = None

# --- Playlist Implementations ---

class SinglyPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0

    def _has_id(self, song_id):
        curr = self.head
        while curr:
            if curr.song.song_id == song_id:
                return True
            curr = curr.next
        return False

    def add_song(self, song):
        if self._has_id(song.song_id):
            print(f"Rejected: Duplicate ID {song.song_id}.")
            return False
        new_node = SinglyNode(song)
        if not self.head:
            self.head = self.tail = self.current = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1
        return True

    def insert_song(self, position, song):
        if position < 0 or position > self.size:
            print(f"Rejected: Out-of-range position {position}.")
            return False
        if self._has_id(song.song_id):
            print(f"Rejected: Duplicate ID {song.song_id}.")
            return False
            
        new_node = SinglyNode(song)
        if position == 0:
            new_node.next = self.head
            self.head = new_node
            if not self.tail:
                self.tail = new_node
        elif position == self.size:
            self.tail.next = new_node
            self.tail = new_node
        else:
            curr = self.head
            for _ in range(position - 1):
                curr = curr.next
            new_node.next = curr.next
            curr.next = new_node
            
        self.size += 1
        if not self.current:
            self.current = new_node
        return True

    def remove_song(self, song_id):
        if not self.head:
            print("Rejected: Playlist is empty.")
            return False

        curr = self.head
        prev = None
        while curr and curr.song.song_id != song_id:
            prev = curr
            curr = curr.next

        if not curr:
            print(f"Rejected: ID {song_id} not found.")
            return False

        # Handle current pointer update if the removed node is current
        if curr == self.current:
            if curr.next:
                self.current = curr.next
            else:
                # Find predecessor for singly linked list
                pred = self.head
                while pred and pred.next != curr:
                    pred = pred.next
                self.current = pred

        # Unlink node
        if prev:
            prev.next = curr.next
        else:
            self.head = curr.next
            
        if curr == self.tail:
            self.tail = prev
            
        self.size -= 1
        if self.size == 0:
            self.head = self.tail = self.current = None
        return True

    def search_song(self, title):
        results = []
        curr = self.head
        target = title.lower()
        while curr:
            if curr.song.title.lower() == target:
                results.append(curr.song)
            curr = curr.next
        return results

    def current_song(self):
        return self.current.song if self.current else None

    def next_song(self):
        if not self.current:
            return None
        if not self.current.next:
            print("Boundary reached: End of playlist.")
            return self.current.song
        self.current = self.current.next
        return self.current.song

    def display_playlist(self):
        if not self.head:
            print("Playlist is empty.")
            return
        curr = self.head
        songs = []
        while curr:
            songs.append(str(curr.song))
            curr = curr.next
        print(" -> ".join(songs))

    def total_duration(self):
        total = 0
        curr = self.head
        while curr:
            total += curr.song.duration
            curr = curr.next
        return total

    def reverse_playlist(self):
        prev = None
        curr = self.head
        self.tail = self.head
        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        self.head = prev


class DoublyPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0

    def _has_id(self, song_id):
        curr = self.head
        while curr:
            if curr.song.song_id == song_id: return True
            curr = curr.next
        return False

    def add_song(self, song):
        if self._has_id(song.song_id):
            print(f"Rejected: Duplicate ID {song.song_id}.")
            return False
        new_node = DoublyNode(song)
        if not self.head:
            self.head = self.tail = self.current = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1
        return True

    def insert_song(self, position, song):
        if position < 0 or position > self.size:
            print(f"Rejected: Out-of-range position {position}.")
            return False
        if self._has_id(song.song_id):
            print(f"Rejected: Duplicate ID {song.song_id}.")
            return False

        new_node = DoublyNode(song)
        if position == 0:
            new_node.next = self.head
            if self.head:
                self.head.prev = new_node
            self.head = new_node
            if not self.tail:
                self.tail = new_node
        elif position == self.size:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        else:
            curr = self.head
            for _ in range(position):
                curr = curr.next
            new_node.prev = curr.prev
            new_node.next = curr
            curr.prev.next = new_node
            curr.prev = new_node
            
        self.size += 1
        if not self.current:
            self.current = new_node
        return True

    def remove_song(self, song_id):
        if not self.head:
            print("Rejected: Playlist is empty.")
            return False

        curr = self.head
        while curr and curr.song.song_id != song_id:
            curr = curr.next

        if not curr:
            print(f"Rejected: ID {song_id} not found.")
            return False

        if curr == self.current:
            self.current = curr.next if curr.next else curr.prev

        if curr.prev:
            curr.prev.next = curr.next
        else:
            self.head = curr.next

        if curr.next:
            curr.next.prev = curr.prev
        else:
            self.tail = curr.prev

        self.size -= 1
        if self.size == 0:
            self.head = self.tail = self.current = None
        return True

    def search_song(self, title):
        results = []
        curr = self.head
        target = title.lower()
        while curr:
            if curr.song.title.lower() == target:
                results.append(curr.song)
            curr = curr.next
        return results

    def current_song(self):
        return self.current.song if self.current else None

    def next_song(self):
        if not self.current: return None
        if not self.current.next:
            print("Boundary reached: End of playlist.")
            return self.current.song
        self.current = self.current.next
        return self.current.song

    def previous_song(self):
        if not self.current: return None
        if not self.current.prev:
            print("Boundary reached: Start of playlist.")
            return self.current.song
        self.current = self.current.prev
        return self.current.song

    def display_playlist(self):
        if not self.head:
            print("Playlist is empty.")
            return
        curr = self.head
        songs = []
        while curr:
            songs.append(str(curr.song))
            curr = curr.next
        print(" <-> ".join(songs))

    def total_duration(self):
        total = 0
        curr = self.head
        while curr:
            total += curr.song.duration
            curr = curr.next
        return total

    def reverse_playlist(self):
        curr = self.head
        while curr:
            curr.prev, curr.next = curr.next, curr.prev
            curr = curr.prev # Move to the original next node
        self.head, self.tail = self.tail, self.head


class CircularPlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.current = None
        self.size = 0

    def _has_id(self, song_id):
        if not self.head: return False
        curr = self.head
        for _ in range(self.size):
            if curr.song.song_id == song_id: return True
            curr = curr.next
        return False

    def add_song(self, song):
        if self._has_id(song.song_id):
            print(f"Rejected: Duplicate ID {song.song_id}.")
            return False
        new_node = CircularNode(song)
        if not self.head:
            self.head = self.tail = self.current = new_node
            new_node.next = new_node
        else:
            new_node.next = self.head
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1
        return True

    def insert_song(self, position, song):
        if position < 0 or position > self.size:
            print(f"Rejected: Out-of-range position {position}.")
            return False
        if self._has_id(song.song_id):
            print(f"Rejected: Duplicate ID {song.song_id}.")
            return False

        new_node = CircularNode(song)
        if position == 0:
            new_node.next = self.head
            self.tail.next = new_node
            self.head = new_node
        elif position == self.size:
            new_node.next = self.head
            self.tail.next = new_node
            self.tail = new_node
        else:
            curr = self.head
            for _ in range(position - 1):
                curr = curr.next
            new_node.next = curr.next
            curr.next = new_node
            
        self.size += 1
        if not self.current:
            self.current = new_node
        return True

    def remove_song(self, song_id):
        if not self.head:
            print("Rejected: Playlist is empty.")
            return False

        curr = self.head
        prev = self.tail
        for _ in range(self.size):
            if curr.song.song_id == song_id:
                break
            prev = curr
            curr = curr.next
        else:
            print(f"Rejected: ID {song_id} not found.")
            return False

        if curr == self.current:
            self.current = curr.next if self.size > 1 else None

        if self.size == 1:
            self.head = self.tail = self.current = None
        else:
            if curr == self.head:
                self.head = curr.next
            if curr == self.tail:
                self.tail = prev
            prev.next = curr.next

        self.size -= 1
        return True

    def search_song(self, title):
        results = []
        if not self.head: return results
        curr = self.head
        target = title.lower()
        for _ in range(self.size):
            if curr.song.title.lower() == target:
                results.append(curr.song)
            curr = curr.next
        return results

    def current_song(self):
        return self.current.song if self.current else None

    def next_song(self):
        if not self.current: return None
        self.current = self.current.next
        return self.current.song

    def display_playlist(self):
        if not self.head:
            print("Playlist is empty.")
            return
        curr = self.head
        songs = []
        for _ in range(self.size):
            songs.append(str(curr.song))
            curr = curr.next
        print(" -> ".join(songs) + f" -> (back to {self.head.song.title})")

    def total_duration(self):
        total = 0
        if not self.head: return total
        curr = self.head
        for _ in range(self.size):
            total += curr.song.duration
            curr = curr.next
        return total

    def reverse_playlist(self):
        if self.size <= 1: return
        prev = self.tail
        curr = self.head
        self.tail = self.head
        
        for _ in range(self.size):
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
            
        self.head = prev