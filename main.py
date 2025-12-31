import sys
import os
import curses

# windows
if os.name == 'nt':
    import msvcrt

    def getch():
        return msvcrt.getch().decode()
# unix
else:
    import tty
    import termios

    def getch():
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(sys.stdin.fileno())
            ch = sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        return ch

def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')



# this function will add programs to the dictionary contacts
def addContact(name, phone=None, email=None):
    contacts[name] = {
        'phone': phone,
        'email': email
    }

def printContacts():
    print(f"Name: {name}")
    print(f"  Phone: {details['phone']}")
    print(f"  Email: {details['email']}")
    print()

def searchContacts(contacts):
    search = ""
    print("Search. press [Enter] to exit):")
    while True:
        clear_console()
        print(f"Search: {search}")
        found = False
        for name, info in contacts.items():
            if (search.lower() in name.lower() or
                search.lower() in info.get('phone', '').lower() or
                search.lower() in info.get('email', '').lower()):
                print(f"- {name}: {info}")
                found = True
        if not found and search:
            print("No results found.")

        print("\nType your search. [Backspace to delete, Enter to quit]")
        ch = getch()
        #handle Enter key 
        if ch in ('\r', '\n'):
            break
        #handle Backspace 
        elif ch in ('\x08', '\x7f'):
            search = search[:-1]
        #ignore special keys 
        elif len(ch) == 1 and ch.isprintable():
            search += ch


def deleteContact():
    print("Contact to be deleted here")

#def editContact():

def main():
    print("Basic contact book CLI application.")
    # - **Description:** Manage a list of contacts (name, phone, email) in the CLI.
    #- **Features:**
    # - Add, search, and delete contacts
    # - Store contacts in a list or dictionary

    contacts = {}
    contacts = {
    "Alice": {"phone": "1234567890", "email": "alice@example.com"},
    "Bob": {"phone": "9876543210", "email": "bob@example.com"},
    "Charlie": {"phone": "5555555555", "email": "charlie123@gmail.com"},
    }
    # temporary placeholder for testing. 
    #empty dictional contacts made
    
    print("Contacts Options:")
    while True:
        print("\nAdd - 1")
        print("Search - 2")
        print("Delete - 3")
        print("Exit - 4")
        choice = input(": ")

        if choice == "1":
            addContact()
        elif choice == "2":
            searchContacts(contacts)
        elif choice == "3":
            deleteContact()
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()
    #searchContacts(contacts)
