import mysql.connector

db=mysql.connector.connect(
    host="localhost",
    user="root",
    password="123456",
    database="notes_db"

)
cursor=db.cursor()

while True:
    print("1. Add Note")
    print("2. View Notes")
    print("3. Search Note")
    print("4. Update Note")
    print("5. Delete Note")
    print("6. Exit")

    choice=input("Enter your choice: ")

    from datetime import datetime

    def add_note():
        title=input("Enter note title: ")
        content=input("Enter note content: ")
        created_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        query="INSERT INTO notes (title, content, created_at) VALUES (%s, %s, %s)"
        values=(title, content, created_at)

        cursor.execute(query, values)
        db.commit()
        print("Note added successfully.")
    
    def view_notes():
        cursor.execute("SELECT * FROM notes")
        records=cursor.fetchall()

        for  note in records:
            print(note)

    def search_note():
        key=input("Enter keyword to search in title or content: ")
        query="SELECT * FROM notes WHERE title LIKE %s OR content LIKE %s"
        like_key="%"+key+"%"
        cursor.execute(query, (like_key, like_key))
        results=cursor.fetchall()

        if results:
            for note in results:
                print(note)
        else:
            print("No matching notes found.")

    def update_note():
        note_id=input("Enter note ID to update: ")
        new_title=input("Enter new title: ")
        new_content=input("Enter new content: ")

        query="UPDATE notes SET title=%s, content=%s WHERE id=%s"
        values=(new_title, new_content, note_id)

        cursor.execute(query, values)
        db.commit()


        if cursor.rowcount>0:
            print("Note updated successfully.")
        else:
            print("Note not found.")

    def delete_note():
        note_id=input("Enter note ID to delete: ")

        query="DELETE FROM notes WHERE id=%s"
        cursor.execute(query, (note_id,))
        db.commit()

        if cursor.rowcount>0:
            print("Note deleted successfully.")
        else:
            print("Note not found.")

    if choice=='1':
        add_note()
    elif choice=='2':
        view_notes()
    elif choice=='3':
        search_note
    elif choice=='4':
        update_note()
    elif choice=='5':
        delete_note()
    elif choice=='6':
        break
    else:
        print("invalid choice. Please try again.")
