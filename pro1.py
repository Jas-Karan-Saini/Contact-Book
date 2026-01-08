import json

class Contact:
    def __init__(self,name,phone_no,email):
        self.name = name
        self.phone_no = phone_no
        self.email = email
    
    def contactFormat(self) :
        mycontacts = { 
            self.name : {
                "Phone no" : self.phone_no ,
                "Email" : self.email
                }
        }
        return mycontacts
    

class ContactManager() :
    def __init__(self,mycontacts):
        self.mycontacts = mycontacts
   
    def addContact(self):
         n = input("Enter Your Name : ").lower()
         p = int(input("Enter Your Phone no : "))
         e = input("Enter Your Email Address : ").lower()
         contact = Contact(n,p,e)
         c = contact.contactFormat()
         self.mycontacts.update(c)
         print("Your Contact is added")
        
    def searchContact(self):
         search = input("Enter the name :").lower()
         print(self.mycontacts.get(search, "Contact not found"))

    def deleteContact(self):
         delete = input("Enter the name :").lower()
         removed = self.mycontacts.pop(delete,None)

         if removed:
             print("Contact is deleted")

         else :
             print("Contact Not Found")         
         

    def viewAll(self):
        for name, info in self.mycontacts.items():
            print(name, "->", info)
    
    def save(self):
        return self.mycontacts


try:
    with open("Contactlist.txt", "r") as f:
        mycontacts = json.load(f)
except (FileNotFoundError, json.JSONDecodeError):
    mycontacts = {}


Manager = ContactManager(mycontacts)


print("welcome !")

while True :
    print('''
             Press 1 to view all Contacts ,
             Prees 2 to Search The Contact,
             Press 3 to Add The Contact ,
             Press 4 to Delete The Contact 
             press 5 to Save the Changes ,
             Press 6 to Exit The Contact Manager''')
    
    
        

    u = int(input("Press The Button "))

    if u == 1 :
     Manager.viewAll()

    elif u == 2 :
     Manager.searchContact()

    elif u == 3 :
     Manager.addContact()

    elif u == 4 :
     Manager.deleteContact()   

    elif u == 5:
     s = Manager.save()
     with open("Contactlist.txt",'w') as f :
        json.dump(mycontacts,f,indent=4)
        print("Saved Successfully")

    elif u == 6 :
     break
    
print("You have exited the Contact Manager ")
print("Thank you ! for Using Contact Manager ")
