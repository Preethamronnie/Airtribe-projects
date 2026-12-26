# Campus Library Manager

Run `python main.py` on Windows or `python3 main.py` from this folder. The program requires Python 3.12 or later and uses only the standard library.

## Why is LibraryItem abstract, and what happens if DVD forgets to write late_fee()?

`LibraryItem` holds the shared state and borrowing methods, and its abstract `late_fee()` method requires each concrete item type to define how it calculates fees. If `DVD` omits that method, it remains abstract and Python raises a `TypeError` when code tries to create a DVD.

## What happens when you read item.__available from outside the class, and why use is_available()?

Reading `item.__available` raises an `AttributeError` because Python name-mangles the double-underscore attribute inside `LibraryItem`. The public `is_available()` method lets callers read the current state while the class controls changes through its methods.

## What is the difference between LibraryItem.total_items and self.title?

`LibraryItem.total_items` is a class attribute that counts all items created across books, magazines, and DVDs. `self.title` is an instance attribute that stores the title of one specific item.
