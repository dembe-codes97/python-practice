# Contact Book

A command-line program that adds, saves, displays and lets you search contacts with names and phone numbers

## Features

* Add a contact with a name and phone number
* Displays contacts
* Saves contacts
* Search contacts
* Records each add and search with the logger decorator

## \## How to run

## 1\. Install Python.

## 2\. Open a terminal in this folder.

## 3\. Run: python contact\_book.py

\## Example

1=add contact, 2=show contacts, 3=search, 4=quit

Enter choice: 1

Enter name: Test Person

Enter phone: 0000000

Added: Test Person 0000000



## How it works

* Contacts are saved in a file called contacts.txt so they stay after the program closes.
* A logger decorator records each add and search in log.txt.
* The program also stops users from adding commas to their names



## What I learned

* A class is a blueprint, and each method is something the program can do.
* A file lets the program remember data after it closes.
* A decorator wraps a function, so I can add logging without changing the function.
* Debugging: I found a bug where the decorator called itself, and fixed it.

By Dembe

