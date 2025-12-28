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


#def deleteContact():

#def editContact():

def main(stdscr):
    curses.curs_set(0)
    stdscr.clear()
    menu = ["Add", "Search", "Delete", "Exit"]
    current_row = 0
    data = []

    def print_menu():
        stdscr.clear()
        stdscr.addstr(0, 0, "Use arrow keys to move, Enter to select\n")
        for idx, row in enumerate(menu):
            if idx == current_row:
                stdscr.attron(curses.color_pair(1))
                stdscr.addstr(idx + 1, 0, f"> {row}")
                stdscr.attroff(curses.color_pair(1))
            else:
                stdscr.addstr(idx + 1, 0, f"  {row}")
        stdscr.refresh()

    curses.start_color()
    curses.init_pair(1, curses.COLOR_BLACK, curses.COLOR_WHITE)

    while True:
        print_menu()
        key = stdscr.getch()

        if key == curses.KEY_UP and current_row > 0:
            current_row -= 1
        elif key == curses.KEY_DOWN and current_row < len(menu) - 1:
            current_row += 1
        elif key == curses.KEY_ENTER or key in [10, 13]:
            if menu[current_row] == "Add":
                stdscr.clear()
                stdscr.addstr("Enter item to add: ")
                curses.echo()
                item = stdscr.getstr().decode()
                curses.noecho()
                if item:
                    data.append(item)
                    stdscr.addstr(f"Added '{item}'\n")
                else:
                    stdscr.addstr("Nothing entered. Nothing added.\n")
                stdscr.addstr("Press any key to continue...")
                stdscr.getch()
            elif menu[current_row] == "Search":
                stdscr.clear()
                stdscr.addstr("Enter search term: ")
                curses.echo()
                term = stdscr.getstr().decode()
                curses.noecho()
                results = [x for x in data if term.lower() in x.lower()]
                if results:
                    stdscr.addstr("Results:\n")
                    for res in results:
                        stdscr.addstr(f"- {res}\n")
                else:
                    stdscr.addstr("No matches found.\n")
                stdscr.addstr("Press any key to continue...")
                stdscr.getch()
            elif menu[current_row] == "Delete":
                stdscr.clear()
                if not data:
                    stdscr.addstr("No items to delete.\n")
                else:
                    stdscr.addstr("Items:\n")
                    for idx, item in enumerate(data, 1):
                        stdscr.addstr(f"{idx}. {item}\n")
                    stdscr.addstr("Enter item number to delete: ")
                    curses.echo()
                    try:
                        num = int(stdscr.getstr().decode())
                        if 1 <= num <= len(data):
                            removed = data.pop(num - 1)
                            stdscr.addstr(f"Deleted '{removed}'\n")
                        else:
                            stdscr.addstr("Invalid number.\n")
                    except ValueError:
                        stdscr.addstr("Invalid input.\n")
                    curses.noecho()
                stdscr.addstr("Press any key to continue...")
                stdscr.getch()
            elif menu[current_row] == "Exit":
                break

if __name__ == "__main__":
    curses.wrapper(main)
    #searchContacts(contacts)
