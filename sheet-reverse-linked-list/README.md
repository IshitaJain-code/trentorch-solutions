# Reverse a Linked List

Beginner | dsa-sheet | linked-list | linked-list-basics

Reverse a singly linked list and return the new head. Each node has a `val` and a `next` (the next node, or `None` at the end).

The tests show a list as a Python list of its values: `[1, 2, 3]` stands for `1 -> 2 -> 3`.

### Examples

**Example 1**

Input:

```python
reverse_list(head)  # head = 1 -> 2 -> 3 -> 4 -> 5
```

Output:

```text
[5, 4, 3, 2, 1]
```

**Example 2**

Input:

```python
reverse_list(head)  # head = empty list
```

Output:

```text
[]
```

### Constraints

- `0 <= number of nodes <= 100000`
- `-10**9 <= val <= 10**9`
