# Contiguous List in C

This project implements the List ADT using a fixed array of 10 characters. Each character sits next to the previous one in memory, so reading an element by index takes constant time. Inserting or deleting in the middle takes more work because the surrounding elements must stay in order.

## Build and run

From `Implementations/C_Programming/linked_list_contiguous`, compile both C files with GCC.

```sh
gcc -std=c11 -Wall -Wextra main.c ll.c -o linked_list_contiguous
```

Run `./linked_list_contiguous` on Linux or macOS, or `.\linked_list_contiguous.exe` in Windows PowerShell.

For CLion, open this directory as a CMake project and run the `linked_list_contiguous` target. The [CMake configuration](./CMakeLists.txt) specifies C11 and requires CMake 4.4 or newer.

## How the list works

[ll.h](./ll.h) defines the storage and declares the operations. [ll.c](./ll.c) implements them, and [main.c](./main.c) demonstrates them.

```c
#define MAX 10

typedef struct {
    int count;
    char entry[MAX];
} List;
```

`MAX` is the capacity. `count` tells us how many slots belong to the list. For example, when `count` is 4, the last element is at index 3 and the next free slot is at index 4.

| Operation | Valid index for a list of size n |
| --- | --- |
| Read, replace, or delete | 0 through n − 1 |
| Insert, if space remains | 0 through n |

**Why does the demo start with a size of 5?** In the [current implementation](./ll.c), `createList()` uses `List list = {5};`. The first member, `count`, receives 5. C initializes every character in `entry` to `'\0'`. The first five slots therefore count as elements even though their characters are invisible when printed. Use `List list = {0};` to start empty.

## Calling the functions

The functions take the list address first. This example starts with an empty list and shows how to read a character through an output parameter.

```c
List list = {0};
char value;

insertLast(&list, 'A');
insertLast(&list, 'B');

if (getAt(&list, 1, &value)) {
    printf("%c\n", value);  // B
}
```

`&list` gives the function access to the original list. `&value` gives it a place to write the character, leaving the Boolean return value available to report success.

## Operations and complexity

The table gives the intended running time for a list of **n** elements and a valid index **i**.

| Function | Purpose | Time |
| --- | --- | --- |
| `createList()` | Initialize the fixed-size structure | O(1) for fixed capacity |
| `isEmpty()`, `isFull()`, `listSize()` | Inspect the count | O(1) |
| `insertLast()` | Append a character if space remains | O(1) |
| `insertAt()` | Make room at index i and insert a character | O(n) worst case |
| `retriveAt()` | Return a character directly | O(1) |
| `getAt()` | Copy a character into a caller-provided variable | O(1) |
| `replaceAt()` | Overwrite one character without changing the size | O(1) |
| `deleteAt()` | Save the removed character and close the gap | O(n) worst case |
| `printList()` | Visit and print each element in order | O(n) |

The list reserves space for `MAX` characters. Shifting elements in place uses O(1) extra space.

## Why the direction of a shift matters

To insert `E` at index 2 in `[A, B, C, D]`, first protect the last character. Copy `D` to index 4 before copying `C` to index 3. Reversing those steps would overwrite `D` before it could be copied.

| Intended step | 0 | 1 | 2 | 3 | 4 | Count |
| --- | --- | --- | --- | --- | --- | --- |
| Start | A | B | C | D | — | 4 |
| Copy D right | A | B | C | D | D | 4 |
| Copy C right | A | B | C | C | D | 4 |
| Write E and increase the count | A | B | **E** | C | D | 5 |
| Delete E, shift left, and decrease the count | A | B | C | D | — | 4 |

A dash marks an unused slot. Deletion can leave an old character there because traversal stops at `count`. Inserting at index i moves **n − i** characters. Deleting at the same index moves **n − i − 1**.

## Known issues in [e4c61cd](https://github.com/yasiruKodikara/Data-Structures-and-Algorithms/commit/e4c61cdf442867c726efa54eee79918392b586ab)

- **Insertion.** The loop starts at `i = index` and tests `i > index`, so it never shifts any characters. A middle insertion overwrites the existing character and increases the count. The loop should start at `count`, copy `entry[i - 1]` into `entry[i]`, and decrement `i` once per iteration. Check for a full list before writing.
- **Index checks.** Reading, replacing, and deleting must reject `index == count`. Both `replaceAt()` and `retriveAt()` currently continue after printing an index warning. Invalid indices can cause out-of-bounds access.
- **Deletion status.** `deleteAt()` returns `false` for a rejected index but reaches the end without returning `true` after deletion. Avoid relying on its success value until that return is added.
