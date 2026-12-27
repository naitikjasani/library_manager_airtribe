<p align="center">
  <img src="assets/banner.svg" alt="Campus Library Manager: books, magazines and a DVD on a shelf" width="100%">
</p>

<p align="center">
  A small Python program that lends books, magazines and DVDs to library members,<br>
  and refuses invalid requests with a clear message instead of crashing.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white" alt="Python 3.12 or later">
  <img src="https://img.shields.io/badge/dependencies-none-4f8f7f" alt="No dependencies">
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="#features">Features</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#project-structure">Project structure</a> ·
  <a href="#reflection">Reflection</a>
</p>

## Quick start

You need Python 3.12 or later. There is nothing to install.

```bash
git clone https://github.com/naitikjasani/library_manager_airtribe.git
cd library_manager_airtribe
python3 main.py
```

On Windows, use `python main.py`.

<p align="center">
  <img src="assets/demo.svg" alt="Terminal output: Alice borrows a book, Bob is refused the same book, and late fees print for each item type" width="760">
</p>

The full run is saved in [`output.txt`](output.txt).

## Features

- **Three item types.** Each has its own details and its own late fee.
- **Borrowing limits.** A member can hold 3 items by default, or any limit you set.
- **Clear refusals.** You get a readable message if an item is already borrowed, the limit is reached, or the item was never borrowed.
- **Protected data.** Availability and borrowed lists change only through methods.

| Item | Extra detail | Late fee per day | 3 days late |
| --- | --- | ---: | ---: |
| Book | Author | Rs 2 | Rs 6 |
| Magazine | Issue number | Rs 1 | Rs 3 |
| DVD | Duration in minutes | Rs 5 | Rs 15 |

## How it works

`Book`, `Magazine` and `DVD` inherit from the abstract class `LibraryItem`. A `Member` can borrow any of them.

```mermaid
classDiagram
    direction TB
    class LibraryItem {
        <<abstract>>
        +total_items$
        +title
        +item_id
        -__available
        +is_available()
        +mark_borrowed()
        +mark_returned()
        +late_fee(days_late)*
    }
    class Book {
        +author
        +late_fee(days_late)
        +describe()
    }
    class Magazine {
        +issue_number
        +late_fee(days_late)
        +describe()
    }
    class DVD {
        +duration_minutes
        +late_fee(days_late)
        +describe()
    }
    class Member {
        +name
        +member_id
        +max_items
        -__borrowed
        +borrow(item)
        +return_item(item, days_late)
        +borrowed_titles()
    }
    LibraryItem <|-- Book
    LibraryItem <|-- Magazine
    LibraryItem <|-- DVD
    Member --> LibraryItem : borrows
```

Every borrow request passes two checks before anything changes:

```mermaid
flowchart LR
    A["borrow(item)"] --> B{"Item available?"}
    B -- No --> X["ValueError:<br>already borrowed"]
    B -- Yes --> C{"Under the limit?"}
    C -- No --> Y["ValueError:<br>limit reached"]
    C -- Yes --> D["Mark borrowed,<br>add to list"]
```

## Project structure

```text
library_manager_airtribe/
├── models.py     # LibraryItem, Book, Magazine, DVD and Member
├── main.py       # Demo of every feature
├── output.txt    # Console output of the final run
├── assets/       # Images used in this README
└── README.md
```

## Reflection

### Why is LibraryItem abstract, and what happens if DVD forgets to write late_fee()?

`LibraryItem` is only a shared base: the library lends books, magazines and DVDs, never a plain "item", and there is no sensible default late fee. Marking `late_fee()` with `@abstractmethod` forces every item type to define its own. If `DVD` left it out, the class definition would still load, but creating a `DVD(...)` object would raise a `TypeError`.

### What happens when you read item.\_\_available from outside the class, and why do we use is_available() instead?

It raises an `AttributeError`, because Python renames `__available` inside the class to `_LibraryItem__available` (name mangling), so the plain name does not exist on the object. We use `is_available()` so outside code can read the status without changing it by accident. The status then changes only through `mark_borrowed()` and `mark_returned()`.

### What is the difference between LibraryItem.total_items and self.title?

`LibraryItem.total_items` is a class attribute: there is one copy, shared by every item, so it can count all the objects created. `self.title` is an instance attribute, set in `__init__`, so each object has its own value. Changing one book's title does not affect any other item.

---

<p align="center">Core project for the Airtribe backend Python course.</p>
