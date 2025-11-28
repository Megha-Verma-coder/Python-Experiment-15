class Person:
    def __init__(self, name, age, gender, city, occupation):
        self.name = name
        self.age = age
        self.gender = gender
        self.city = city
        self.occupation = occupation

    def show_details(self):
        print(f"Name: {self.name}, Age: {self.age}, Gender: {self.gender}, City: {self.city}, Occupation: {self.occupation}")

# Creating five Person objects
p1 = Person("Amit", 30, "Male", "Delhi", "Engineer")
p2 = Person("Sara", 25, "Female", "Mumbai", "Designer")
p3 = Person("John", 28, "Male", "Bangalore", "Developer")
p4 = Person("Meena", 35, "Female", "Chennai", "Doctor")
p5 = Person("Raj", 40, "Male", "Hyderabad", "Teacher")

# Displaying details
p1.show_details()
p2.show_details()
p3.show_details()
p4.show_details()
p5.show_details()