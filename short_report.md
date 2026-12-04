# Music Playlist: Design and Analysis Report

## 1. Design Diagrams

The engine utilizes three distinct linked-list topologies to manage song metadata and simulate playback navigation. Each node encapsulates a `Song` data object. A `current` pointer tracks the active playback position, while `head` and `tail` pointers manage the boundaries of the list.

### 1.1 Singly Linked Playlist

Nodes contain song data and a single `next` reference. Traversal is strictly forward. The `tail` node's `next` reference is `null`.

  [Head]        [Node A]        [Node B]        [Tail: Node C]
  (current)         |               |               |
    v                    v               v               v
+--------+      +--------+      +--------+      +--------+
| Song A |----->| Song B |----->| Song C |----->|  null  |
+--------+      +--------+      +--------+      +--------+

### 1.2 Doubly Linked Playlist

Nodes contain next and prev references. This enables O(1) backward navigation. The head's prev is null, and the tail's next is null.

  [Head]        [Node A]        [Node B]        [Tail: Node C]
  (current)         |               |               |
    v                    v               v               v
+--------+      +--------+      +--------+      +--------+
|  null  |<-----| Song A |<====>| Song B |<====>| Song C |-----> null
+--------+      +--------+      +--------+      +--------+

### 1.3 Circular Singly Linked Playlist

Nodes contain a single next reference. The tail's next points back to the head, creating a continuous loop. Traversal methods must track the node count to prevent infinite loops.

          +---------------------------------------+
      |                                       |
      v                                       |
  [Head]        [Node A]        [Node B]        [Tail: Node C]
  (current)         |               |               |
    v                    v               v               v
+--------+      +--------+      +--------+      +--------+
| Song A |----->| Song B |----->| Song C |------+        |
+--------+      +--------+      +--------+      +--------+

## 2. Complexity Analysis

### 2.1 Time Complexity Table

Assumption: N is the number of songs in the playlist. Because the requirements strictly mandate rejecting duplicate IDs and forbid the use of built-in hash sets for the core engine structure, validating uniqueness requires an O(N) linear scan before insertion.

| Operation   | Singly Linked | Doubly Linked | Circular Singly |
| ---------------- | ------------- | ------------- | --------------- |
| add_song             | O(N)          | O(N)          | O(N)            |
| insert_song      | O(N)          | O(N)          | O(N)            |
| remove_song      | O(N)          | O(N)          | O(N)            |
| search_song      | O(N)          | O(N)          | O(N)            |
| current_song     | O(1)          | O(1)          | O(1)            |
| next_song        | O(1)          | O(1)          | O(1)            |
| previous_song    | N/A           | O(1)          | N/A             |
| display_playlist | O(N)          | O(N)          | O(N)            |
| total_duration   | O(N)          | O(N)          | O(N)            |
| reverse_playlist | O(N)          | O(N)          | O(N)            |

### 2.2 Auxiliary Space Complexity

Data Structure Storage: O(N) for all variants to maintain the linked nodes and the Song objects.
Operations:
search_song requires O(K) auxiliary space, where K is the number of matching songs, to store and return the collection of results.
All other operations (insertion, deletion, reversal, navigation) are performed strictly via pointer manipulation and require O(1) auxiliary space.

## 3. Per-Node Memory Overhead & Variant Comparison

Assuming a 64-bit architecture where a memory reference (pointer) consumes 8 bytes, and excluding the base memory footprint of the Song data object itself:
Singly Linked Node: 8 bytes (1 pointer: next).
Doubly Linked Node: 16 bytes (2 pointers: next, prev).
Circular Singly Node: 8 bytes (1 pointer: next).
Comparison: The Doubly Linked variant consumes 100% more memory per node for structural pointers compared to the Singly and Circular variants. However, this overhead buys bidirectional traversal capabilities.

### Variant Selection for Backward Navigation

If a playlist must support efficient backward navigation (e.g., a "Previous Track" button), the Doubly Linked Playlist is the mandatory choice.
Reasoning:
In a Doubly Linked List, moving backward (previous_song) is an O(1) operation because each node maintains a direct prev reference. Conversely, in both Singly and Circular Singly linked lists, there is no backward pointer. To find the previous song, the engine would have to traverse the list from the head until it finds the specific node whose next points to the current node. This makes backward navigation an O(N) operation, which is computationally expensive, highly inefficient for large playlists, and unacceptable for a responsive user interface.

## 4. Pointer Integrity and Edge Case Handling

A critical aspect of this implementation is maintaining the integrity of the head, tail, and current pointers during modifications.

- Empty List State: When the playlist is empty, or when the last remaining song is deleted, head, tail, and current are explicitly set to null.
- Current Pointer on Deletion: If the current song is deleted, the engine checks for a successor. If a successor exists, current is updated to point to it. If the deleted song was the tail (no successor), current falls back to the predecessor. In a circular list, the successor is simply the next node in the loop.
- Boundary Navigation: In linear lists (Singly and Doubly), attempting to advance beyond the tail or move before the head leaves the current pointer unchanged and reports a boundary message. In the Circular list, advancing past the tail seamlessly wraps around to the head.
- Reversal Integrity: The reverse_playlist() method strictly rearranges node pointers in O(N) time. The current pointer remains pointing to the same Song object, even though its position in the list has changed.

## 5. Test Outcomes

Automated assertion-based tests were executed to validate all functional requirements and edge cases outlined in the project brief.
Key Test Scenarios & Outcomes:

- Data Validation: Attempting to create a Song with a negative duration correctly raises a ValueError.
- Duplicate Rejection: Inserting a song with an existing ID into any playlist variant correctly rejects the operation and returns False without modifying the list.
- Boundary Navigation:
  - In the Singly list, calling next_song() at the tail correctly reports the boundary and leaves the current pointer unchanged.
  - In the Doubly list, calling previous_song() at the head behaves identically.
- Current Pointer Integrity on Deletion:
  - Deleting the current song correctly shifts the current pointer to the successor (or predecessor if at the tail).
  - Deleting the only song in the playlist correctly resets head, tail, and current to null.
- Circular Traversal Termination: Tests explicitly verify that display_playlist, search_song, and total_duration in the Circular variant terminate after exactly N iterations, preventing infinite loops.
- Reversal Integrity: Reversing the playlist correctly updates head and tail pointers while preserving the current song reference.
  Result: All automated tests passed successfully, confirming pointer integrity and adherence to the behavioral constraints.
