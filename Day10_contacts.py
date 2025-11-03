contacts={}
for i in range(3):
    name = input("name:")
    phone = input("phone:")
    contacts[name]= phone
    print("contacts:")
    for name, phone in contacts.items():
        print(name,"->",phone)

