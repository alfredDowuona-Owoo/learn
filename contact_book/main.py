from initial_display import display_name
from add_contacts import add_contact
from view_contacts import view_contact
from search_contacts import search_contact
from exit_contacts import exit_contact

###display_name()

while True:
    display_name()
    choice = input("Choose an option between (1-4): ")

    if choice == "1":
        add_contact()
    elif choice== "2":
        view_contact()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        exit_contact()
        break
    else:
        print("🚫Invalid Choice selected, try again by choosing between (1-4)!!")
        


