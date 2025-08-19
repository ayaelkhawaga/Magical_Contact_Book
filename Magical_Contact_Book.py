class Magicalcontact:
    def __init__(self,name,email,phone):
        self.__name=name
        self.__email=email
        self.__phone=phone

    def get_name(self):
        return self.__name   
     
    def get_email(self):
        return self.__email

    def get_phone(self):
        return self.__phone

    def set_email(self,email):
        self.__email=email

    def set_phone(self,phone):
        self.__phone=phone 

    def describe(self):
        return f"name: {self.__name},email: {self.__email},phone: {self.__phone}"       

class WizardOrWitch(Magicalcontact):
    def __init__(self, name, email, phone,wand,house):
        super().__init__(name, email, phone)

        self.__wand=wand

        valid_house=["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]
        if house not in valid_house:
            raise ValueError(f"Invalid house '{house}'. Must be one of {valid_house}")
        self.__house=house

    def get_wand(self):
         return f"{self.__wand['length']}, {self.__wand['wood']}, {self.__wand['core']}"

    def get_house(self):
        return self.__house   

    def describe(self):
        base_desc=super().describe()
        wand_desc=self.get_wand()
        return f"{base_desc}, Wand: {wand_desc}, House: {self.__house}"
    
class MagicalCreature(Magicalcontact):
    def __init__(self, name, email, phone,species,is_tame):
        super().__init__(name, email, phone)  
        self.__species=species
        self.__is_tame=is_tame  

    def describe(self):
        base_desc=super().describe()
        tame_status= "Tame" if self.__is_tame else "Wild"
        return f"{base_desc}, Species: {self.__species}, Status: {tame_status}"

class MagicalContactBook:
    def __init__(self):
        self.__contacts=[]

    def add_contact(self,contact):
        if isinstance(contact, Magicalcontact):
            self.__contacts.append(contact)
        else:
            raise TypeError("Only MagicalContact or its subclasses can be added.")         

    def list_contacts(self):
        for contact in self.__contacts:
            print(contact.describe())

    def find_contact(self,name):
        for contact in self.__contacts:
            if contact.get_name().lower() == name.lower():
                return contact.describe()
        return f"No contact found with name: {name}"

if __name__=="__main__":

    Harry=WizardOrWitch(
        name="harry potter\n",
        email="harrypotter@gmail.com\n",
        phone="01058734991\n",
        wand={"core": "phoneix feather","wood": "holly","length": "11 inches\n"},
        house="Gryffindor"
    )

    Lily=WizardOrWitch(
        name="lily potter\n",
        email="lilypotter@gmail.com\n",
        phone="01048632775\n",
        wand={"core": "unicorn hair","wood": "willow","length": "10 inches"},
        house="Gryffindor"
    )

    book=MagicalContactBook()
    book.add_contact(Harry)
    book.add_contact(Lily)

    print("all contacts:")            
    book.list_contacts()

