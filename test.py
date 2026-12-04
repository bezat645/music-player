# demo_and_tests.py
from music_playlist import Song, SinglyPlaylist, DoublyPlaylist, CircularPlaylist

def run_section_7_demo():
    print("="*50)
    print("SECTION 7: EXAMPLE DEMONSTRATION")
    print("="*50)
    
    song_a = Song(1, "A", "Artist1", "Album1", 180)
    song_b = Song(2, "B", "Artist2", "Album2", 240)
    song_c = Song(3, "C", "Artist3", "Album3", 200)

    # --- Singly ---
    print("\n[Singly Linked Playlist]")
    s_list = SinglyPlaylist()
    s_list.add_song(song_a); s_list.add_song(song_b); s_list.add_song(song_c)
    s_list.display_playlist()
    print(f"Total duration: {s_list.total_duration()}s") # Expect 620
    
    s_list.next_song(); s_list.next_song() # Move to C
    print(f"Current: {s_list.current_song().title}")
    s_list.next_song() # Attempt to advance beyond C
    
    # --- Doubly ---
    print("\n[Doubly Linked Playlist]")
    d_list = DoublyPlaylist()
    d_list.add_song(song_a); d_list.add_song(song_b); d_list.add_song(song_c)
    d_list.display_playlist()
    
    d_list.next_song() # Move to B
    print(f"Current: {d_list.current_song().title}")
    d_list.next_song() # Move to C
    print(f"Current: {d_list.current_song().title}")
    d_list.previous_song() # Move back to B
    print(f"Current after previous: {d_list.current_song().title}")

    # --- Circular ---
    print("\n[Circular Singly Linked Playlist]")
    c_list = CircularPlaylist()
    c_list.add_song(song_a); c_list.add_song(song_b); c_list.add_song(song_c)
    c_list.display_playlist()
    
    c_list.next_song(); c_list.next_song() # Move to C
    print(f"Current: {c_list.current_song().title}")
    c_list.next_song() # Wrap to A
    print(f"Current after wrap: {c_list.current_song().title}")

    # --- Deletion & Reversal Scenario (Using Doubly for clarity) ---
    print("\n[Deletion and Reversal Scenario]")
    test_list = DoublyPlaylist()
    test_list.add_song(song_a); test_list.add_song(song_b); test_list.add_song(song_c)
    test_list.current = test_list.head.next # Select B
    
    print(f"Before delete - Current: {test_list.current_song().title}")
    test_list.remove_song(2) # Delete B
    print(f"After delete B - Order: ", end="")
    test_list.display_playlist()
    print(f"Current after delete: {test_list.current_song().title}") # Expect C
    print(f"Total duration: {test_list.total_duration()}s") # Expect 380
    
    test_list.reverse_playlist()
    print("After reverse - Order: ", end="")
    test_list.display_playlist()
    print(f"Current after reverse: {test_list.current_song().title}") # Expect C

def run_automated_tests():
    print("\n" + "="*50)
    print("AUTOMATED EDGE CASE TESTS")
    print("="*50)
    
    # 1. Reject invalid duration
    try:
        Song(99, "Bad", "Art", "Alb", -10)
        assert False, "Should have raised ValueError"
    except ValueError:
        print("[PASS] Rejected invalid duration.")

    # 2. Reject duplicate IDs
    pl = SinglyPlaylist()
    pl.add_song(Song(1, "S1", "A", "Al", 100))
    assert pl.add_song(Song(1, "S2", "A", "Al", 100)) == False
    print("[PASS] Rejected duplicate ID.")

    # 3. Out-of-range insertion
    assert pl.insert_song(5, Song(2, "S2", "A", "Al", 100)) == False
    print("[PASS] Rejected out-of-range position.")

    # 4. Empty list operations
    empty_pl = DoublyPlaylist()
    assert empty_pl.current_song() is None
    assert empty_pl.remove_song(1) == False
    print("[PASS] Handled empty list operations gracefully.")

    # 5. Circular traversal termination
    c_pl = CircularPlaylist()
    c_pl.add_song(Song(1, "C1", "A", "Al", 100))
    c_pl.add_song(Song(2, "C2", "A", "Al", 100))
    
    # Traverse exactly size times
    visited = []
    for _ in range(c_pl.size):
        visited.append(c_pl.current_song().title)
        c_pl.next_song()
    assert visited == ["C1", "C2"], "Circular traversal failed to visit exactly once"
    print("[PASS] Circular traversal terminates correctly without infinite loop.")

    # 6. Search case-insensitivity
    s_pl = SinglyPlaylist()
    s_pl.add_song(Song(1, "Bohemian Rhapsody", "Queen", "Night", 354))
    res = s_pl.search_song("bohemian rhapsody")
    assert len(res) == 1 and res[0].title == "Bohemian Rhapsody"
    print("[PASS] Case-insensitive search works.")

    print("\n[ALL TESTS PASSED SUCCESSFULLY]")

if __name__ == "__main__":
    run_section_7_demo()
    run_automated_tests()