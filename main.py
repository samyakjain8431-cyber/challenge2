import json
import os

DATA_FILE = "notes.json"

# Load notes from file
def load_notes():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

# Save notes to file
def save_notes(notes):
    with open(DATA_FILE, "w") as f:
        json.dump(notes, f, indent=4)

# Create a new note
def create_note():
    title = input("Enter note title: ")
    content = input("Enter note content: ")

    notes = load_notes()
    note_id = len(notes) + 1

    notes.append({
        "id": note_id,
        "title": title,
        "content": content
    })

    save_notes(notes)
    print("Note added successfully!")

# View all notes
def view_notes():
    notes = load_notes()
    if not notes:
        print("No notes found.")
        return
    for note in notes:
        print(f"\nID: {note['id']}")
        print(f"Title: {note['title']}")
        print(f"Content: {note['content']}")

# Search notes
def search_notes():
    keyword = input("Enter keyword to search: ").lower()
    notes = load_notes()
    found = False

    for note in notes:
        if keyword in note["title"].lower() or keyword in note["content"].lower():
            print(f"\nID: {note['id']}")
            print(f"Title: {note['title']}")
            print(f"Content: {note['content']}")
            found = True

    if not found:
        print("No matching notes found.")

# Edit a note
def edit_note():
    note_id = int(input("Enter note ID to edit: "))
    notes = load_notes()

    for note in notes:
        if note["id"] == note_id:
            note["title"] = input("Enter new title: ")
            note["content"] = input("Enter new content: ")
            save_notes(notes)
            print("Note updated!")
            return

    print("Note not found.")

# Delete a note
def delete_note():
    note_id = int(input("Enter note ID to delete: "))
    notes = load_notes()
    new_notes = [note for note in notes if note["id"] != note_id]

    if len(new_notes) == len(notes):
        print("Note not found.")
    else:
        save_notes(new_notes)
        print("Note deleted!")

# Main menu
def main():
    while True:
        print("\n--- PERSONAL KNOWLEDGE VAULT ---")
        print("1. Create Note")
        print("2. View Notes")
        print("3. Search Notes")
        print("4. Edit Note")
        print("5. Delete Note")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            create_note()
        elif choice == "2":
            view_notes()
        elif choice == "3":
            search_notes()
        elif choice == "4":
            edit_note()
        elif choice == "5":
            delete_note()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()