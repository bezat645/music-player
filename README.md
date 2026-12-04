
# Music Playlist Assignment 

A core logic simulation of a music playlist  built from scratch in Python. This project demonstrates the implementation and comparison of three fundamental linked-list data structures: **Singly Linked**, **Doubly Linked**, and **Circular Singly Linked** lists.

## Project Overview
This engine manages song metadata and simulates playback navigation by manipulating node references. It strictly avoids using built-in Python collections (like `list`, `dict`, or `deque`) for the core data structures, relying entirely on custom node classes and pointer manipulation.

##  Features
- **Three Playlist Variants:** Singly, Doubly, and Circular linked lists.
- **Full CRUD Operations:** Add, insert at specific positions, remove, and search (case-insensitive).
- **Playback Simulation:** `current_song()`, `next_song()`, and `previous_song()` (for Doubly).
- **Advanced Operations:** In-place list reversal and total duration calculation.
- **Robust Edge-Case Handling:** Duplicate ID rejection, boundary navigation limits, and safe pointer updates upon deletion.

##  File Structure
```text
.
├── music_playlist.py    # Core data models and linked-list implementations
├── demo_and_tests.py     # Runnable demonstration script and automated edge-case tests
├── short_report.md             # Design diagrams, complexity analysis, and variant comparison
└── README.md             # Project documentation (this file)

⚙️ Prerequisites

Python 3.6+ (No external third-party libraries are required).
**🚀 How to Run
1. Run the Demonstration & Automated Tests
To see the Section 7 example scenario in action and verify that all edge cases pass, run the test script:

python demo_and_tests.py


**  Expected Output:
The console will print the Section 7 demonstration (Singly, Doubly, and Circular scenarios, including deletion and reversal).
It will then run automated assertions for edge cases (invalid durations, duplicate IDs, empty list operations, circular termination) and print [ALL TESTS PASSED SUCCESSFULLY] if the engine is functioning correctly.
2. Importing into your own scripts
You can import the engine into your own Python files to build custom playlists:

***Implementation Details
Data Model: The Song class enforces positive integer durations upon instantiation.
Pointer Integrity: All insertion and deletion methods meticulously update head, tail, and current references to prevent orphaned nodes or broken chains.
Circular Safety: The CircularPlaylist class tracks its size to ensure that traversal methods (like display and search) break out of the loop after visiting every node exactly once.
Reversal: The reverse_playlist() method strictly rearranges node pointers in O(N) time without swapping the underlying Song data objects or using auxiliary arrays.

*** Documentation
Please refer to report.md for:
ASCII design diagrams of the three list topologies.
Worst-case Time and Auxiliary Space complexity tables.
Per-node memory overhead analysis.
Justification for choosing the Doubly Linked variant for backward navigation.