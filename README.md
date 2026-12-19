# Campus Library Manager

A simple Python OOP application that models a campus library lending books, magazines, and DVDs to members with late-fee calculation, encapsulation, polymorphism, and exception handling.

## Project Structure

- `models.py` — `LibraryItem` (abstract base class), `Book`, `Magazine`, `DVD`, and `Member`.
- `main.py` — Demo script exercising borrowing rules, error handling, polymorphic late fees, class attributes, encapsulation, and abstraction.
- `output.txt` — Full console output from running `main.py`.
- `README.md` — Project overview and reflection answers.

## How to Run

Requires Python 3.12+ with no external packages.

```bash
python3 main.py
```

On Windows:

```powershell
python main.py
```

## Reflection

### 1. Why is `LibraryItem` abstract, and what happens if `DVD` forgets to write `late_fee()`?

`LibraryItem` is abstract because it represents a general concept rather than a specific borrowable item, and there is no single default late-fee rate shared by all item types. Marking `late_fee()` with `@abstractmethod` enforces a contract that every subclass must define its own fee calculation. If `DVD` forgets to implement `late_fee()`, Python raises a `TypeError` as soon as you try to instantiate a `DVD` object.

### 2. What happens when you read `item.__available` from outside the class, and why do we use `is_available()` instead?

Reading `item.__available` from outside the class raises an `AttributeError` because Python applies name mangling to double-underscore attributes (internally renaming it to `_LibraryItem__available`). Using `is_available()` provides a controlled, public read-only way to check an item's status without exposing or allowing accidental direct modification of the internal state. This keeps availability changes strictly inside `mark_borrowed()` and `mark_returned()`.

### 3. What is the difference between `LibraryItem.total_items` and `self.title`?

`LibraryItem.total_items` is a **class attribute** stored on the class itself and shared across all `LibraryItem` objects (and its subclasses), so incrementing it tracks the total count of items created. `self.title` is an **instance attribute** stored separately on each individual object, allowing every book, magazine, or DVD to have its own unique title.
