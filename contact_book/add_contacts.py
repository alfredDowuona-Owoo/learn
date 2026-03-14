from contacts import contacts, names_set

def add_contact():
    name = input("Please Enter the Name: ").strip().title()
    if name in names_set:
        print("Error,🚫🚫Similar Name already exist in contact")
        return
    
    phone_number = input("Please Add the phone number: ").strip()
    contact = {
        "name":name,
        "phone_number": phone_number
                }
    contacts.append(contact)
    names_set.add(name)
    print(f"✅✅{name} has been successfully added to the contact list")