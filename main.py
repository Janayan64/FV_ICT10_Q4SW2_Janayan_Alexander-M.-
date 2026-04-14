from pyscript import document

class Human:
    def __init__(self, name, age, address):
        self.name = name
        self.age = age
        self.address = address

    def verify(self):
        return "Verifying human identity..."

    def send_mail(self):
        return "Sending mail..."



classmates = [
    Human("Lucas", 16, "Emerald"),
    Human("Jairo", 16, "Emerald"),
    Human("Adrian", 16, "Emerald"),
    Human("Alex", 16, "Emerald"),
    Human("Gio", 16, "Topaz"),
   
]



def add_classmate(event=None):
    name_input = document.getElementById("nameInput")
    age_input = document.getElementById("ageInput")
    address_input = document.getElementById("addressInput")

    name = name_input.value.strip()
    age = age_input.value.strip()
    address = address_input.value.strip()

    if name == "" or age == "" or address == "":
        return


    person = Human(name, age, address)
    classmates.append(person)


    name_input.value = ""
    age_input.value = ""
    address_input.value = ""


   show_classmate()



def show_classmate(event=None):
    list_div = document.getElementById("show_classmate")
    list_div.innerHTML = ""

    for person in classmates:
        list_div.innerHTML += (
            f"<p>Hi! I am {person.name}, {person.age} years old, "
            f"from {person.address}.</p>"
        )