# personal_library.py
# A simple console library + wishlist manager

import json
import os

# File where we'll save our books
DATA_FILE = "my_library.json"


def load_data():
    if not os.path.exists(DATA_FILE):
        return {"owned": [], "wishlist": []}
    
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        print("⚠️  Could not read save file. Starting fresh.")
        return {"owned": [], "wishlist": []}


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("→ Saved!")


def show_menu():
    print("\n" + "═" * 40)
    print("  PERSONAL LIBRARY & WISHLIST")
    print("═" * 40)
    print(" 1. Show my books")
    print(" 2. Show wishlist")
    print(" 3. Add book to my library")
    print(" 4. Add book to wishlist")
    print(" 5. Remove book from my library")
    print(" 6. Remove book from wishlist")
    print(" 7. Search in both lists")
    print(" 0. Exit & save")
    print("═" * 40)
    return input("→ Choose [0-7]: ").strip()


def show_list(books, title):
    if not books:
        print(f"\n{title} is empty.")
        return
    
    print(f"\n{title}:")
    print("-" * 36)
    for i, book in enumerate(books, 1):
        print(f"{i:2d}. {book}")
    print("-" * 36)


def add_book(books_list, list_name):
    while True:
        title = input(f"\nBook title to add to {list_name} (or Enter to finish): ").strip()
        if not title:
            break
        if title in books_list:
            print("→ Already in the list!")
        else:
            books_list.append(title)
            print(f"→ Added: {title}")
        print(f"  ({len(books_list)} books in {list_name})")


def remove_book(books_list, list_name):
    if not books_list:
        print(f"\n{list_name} is already empty.")
        return
    
    show_list(books_list, list_name)
    
    while True:
        num = input(f"\nEnter number to remove (or Enter to cancel): ").strip()
        if not num:
            return
        try:
            idx = int(num) - 1
            if 0 <= idx < len(books_list):
                removed = books_list.pop(idx)
                print(f"→ Removed: {removed}")
                break
            else:
                print("Invalid number!")
        except ValueError:
            print("Please enter a number!")


def search_books(data):
    term = input("\nSearch for: ").strip().lower()
    if not term:
        return
    
    print(f"\nResults for '{term}':")
    print("=" * 40)
    
    found = False
    
    for category, books in [("My Library", data["owned"]), ("Wishlist", data["wishlist"])]:
        matches = [b for b in books if term in b.lower()]
        if matches:
            found = True
            print(f"\n{category}:")
            for book in matches:
                print(f"  • {book}")
    
    if not found:
        print("Nothing found :(")


def main():
    print("Welcome to Your Personal Library Manager!\n")
    
    data = load_data()
    
    while True:
        choice = show_menu()
        
        if choice == "1":
            show_list(data["owned"], "MY BOOKS")
        
        elif choice == "2":
            show_list(data["wishlist"], "WISHLIST")
        
        elif choice == "3":
            add_book(data["owned"], "MY LIBRARY")
        
        elif choice == "4":
            add_book(data["wishlist"], "WISHLIST")
        
        elif choice == "5":
            remove_book(data["owned"], "MY LIBRARY")
        
        elif choice == "6":
            remove_book(data["wishlist"], "WISHLIST")
        
        elif choice == "7":
            search_books(data)
        
        elif choice == "0":
            save_data(data)
            print("\nGoodbye! Your library is saved. 📚")
            break
        
        else:
            print("Please choose a valid option (0-7)")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nInterrupted. Saving before exit...")
        data = load_data()   # reload just in case
        save_data(data)
        print("Saved. Bye!")