# Campus Library Manager

A small Python program that lends books, magazines and DVDs to library members.
It needs Python 3.12 or later and no external packages.

```bash
python3 main.py
```

- `models.py`: the item classes and `Member`
- `main.py`: a demo of every feature
- `output.txt`: the console output of the final run

## Reflection

### Why is LibraryItem abstract, and what happens if DVD forgets to write late_fee()?

`LibraryItem` is only a shared base: the library lends books, magazines and DVDs, never a plain "item", and there is no sensible default late fee. Marking `late_fee()` with `@abstractmethod` forces every item type to define its own. If `DVD` left it out, the class definition would still load, but creating a `DVD(...)` object would raise a `TypeError`.

### What happens when you read item.\_\_available from outside the class, and why do we use is_available() instead?

It raises an `AttributeError`, because Python renames `__available` inside the class to `_LibraryItem__available` (name mangling), so the plain name does not exist on the object. We use `is_available()` so outside code can read the status without changing it by accident. The status then changes only through `mark_borrowed()` and `mark_returned()`.

### What is the difference between LibraryItem.total_items and self.title?

`LibraryItem.total_items` is a class attribute: there is one copy, shared by every item, so it can count all the objects created. `self.title` is an instance attribute, set in `__init__`, so each object has its own value. Changing one book's title does not affect any other item.
