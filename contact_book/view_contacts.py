from add_contacts import contacts


def view_contact():
    if not contacts:
        print("🚫Contacts Not in list")
        return
    print("\n ---- All Contacts are below ----")
    for idx, contact in enumerate(contacts, start=1):
        print(f"✅✅ {idx}. {contact["name"]} -- {contact["phone_number"]}")