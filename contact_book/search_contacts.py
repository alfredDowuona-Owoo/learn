from contacts import contacts

def search_contact():
    search_name = input("Enter Name to Search : ").strip().title()
    found = False
    for contact in contacts:
        if contact["name"] == search_name:
            print(f"✅Found : {contact["name"]} -- {contact["phone_number"]}")
            found = True
            break
    if not found:
        print(f"Error,🚫Contact with name {search_name} not found in Contact list")