import datetime

journal_file = "Journal.txt"

class AddtoFile:
    def __init__(self,entry_text):
        self.entry_text = entry_text

    def Adddata(self):
        append_file = open("Journal.txt","a")
        current_time = datetime.datetime.now()
        date_stamp =current_time.strftime("%Y-%m-%d %H:%M:%S")
        append_file.write("\n----------------------------\n")
        append_file.write(f"[{date_stamp}]\n")
        append_file.write(self.entry_text)
        append_file.close()

    def ViewData(self):
        read_file = open("Journal.txt","r")
        print("\n------ All Journal Entries ------\n")
        print(read_file.read())
        read_file.close()

    def SearchEntries(self):
        search_word = input("Enter keyword to read entry: ")
        with open("Journal.txt","r") as journal_file:
            for line_number,text_line in enumerate(journal_file):
                if search_word in text_line:
                    print(line_number,"---",text_line)
       
    def DeleteData(self):
        user_reply = input("Are you sure to delete all information (yes/no): ")
        if user_reply.lower() == "yes":
            journal_file = open("Journal.txt","w")
            print("Data deleted successfully!")
            journal_file.close()
        else:
            print("Delete data canceled")

while True:
    print("\nPlease Select an option:")
    print("1. Add a New Entry")
    print("2. view All Entries")
    print("3. Search for an Entry")
    print("4. Delete All Entries")
    print("5. Exit")

    menu_option = int(input("\nEnter your choice: "))

    if menu_option == 1:
        print("\nEnter your journal entry:\n")
        journal_text = input()
        add_object = AddtoFile(journal_text)
        add_object.Adddata()
        print("Entry added successfully!")

    elif menu_option == 2:
        view_object = AddtoFile(None)
        view_object.ViewData()

    elif menu_option == 3:
        search_object = AddtoFile(None)
        search_object.SearchEntries()

    elif menu_option == 4:
        delete_object = AddtoFile(None)
        delete_object.DeleteData()
        
    elif menu_option == 5:
        print("Thank you for using Personal Journal Manager. Goodbye!")
        break

    else:
        print("Invalid choice!")