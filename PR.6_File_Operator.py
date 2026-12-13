import datetime

class JournalManager:
    def __init__(self):
        self.file = "Journal.txt"

    def add_entry(self):
        try:
            entry = input("\nEnter your journal entry: \n")

            if entry == "":
                print("Entry can't be empty!")

            date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            with open(self.file, "a") as file: 
                file.write("[" + date + "]" +"\n" + entry + "\n\n")

            print("\nEntry added successfully!")

        except PermissionError:
            print("Error: Permission denied!")

        except Exception as error:
            print("Error:",error)


    def view_entries(self):
        try:
            with open(self.file, "r") as file:
                journal_data = file.read()

            if journal_data == "":
                print("No journal entries found. Start by adding a new entry!")

            else:
                print("\nOutput (If the file exists):")
                print("Your Journal Entries:")
                print("-"*30)
                print(journal_data)

        except FileNotFoundError:
            print("Journal file does not exist. Add an entry first. ")

        except Exception as error:
            print("Error:",error)


    def search_entry(self):

        try:
            search = input("\nEnter a keyword or date to search: ")

            date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            with open(self.file, "r") as file:
                all_entries = file.read()
                
            found = False

            entry_list = all_entries.split("\n")

            for data in entry_list:
                if search.lower() in data.lower():
                    print("\nMatching Entries: ")
                    print("-"*30)
                    print("[" + date + "]")
                    print(data)
                    found = True

            if found == False:
                print("No matching entry found.")

        except FileNotFoundError:
            print("Journal file does not exist. Add an entry first. ")

        except Exception as error:
            print("Error:",error)


    def delete_entries(self):

        if input("\nAre you sure you want to delete all entries? (yes/no): ").lower() == "yes":

            try:
                file = open(self.file , "w")
                file.close()

                print("All journal entries have been deleted. ")

            except PermissionError:
                print("Permission denied!")

            except Exception as error:
                print("Error:",error)

        else:
            print("Deletion cancelled. All journal entries are safe.")

    
                

my_journal = JournalManager()

print("\nWelcome to Personal Journal Manager!",end="")

while True:
    print("\nPlease select an option:\n")
    print("1. Add a New Entry")
    print("2. View All Entries")
    print("3. Search for an Entry")
    print("4. Delete All Entries")
    print("5. Exit\n")

    choice = int(input("\nUser Input: \n"))

    match choice:
        case 1:
            my_journal.add_entry()

        case 2:
            my_journal.view_entries()

        case 3:
            my_journal.search_entry()

        case 4:
            my_journal.delete_entries()

        case 5:
            print("\nOutput:")
            print("Thank you for using Personal Journal Manager. Goodbye!\n")
            break

        case _:
            print("\nInvalid option. Please select a valid option from the menu.")