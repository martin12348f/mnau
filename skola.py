class person:
    def __init__(self, id, name, surname, age, gender):
        self.id = id
        self.name = name
        self.surname = surname
        self.age = age
        self.gender = gender

class student(person):
    def __init__(self, id, name, surname, age,  gender, year, school, ):
        self.id = id
        self.name = name
        self.surname = surname
        self.age = age
        self.gender = gender
        self.year = year
        self.school = school

class emloyee(person):
    def __init__(self, id, name, surname, age, gender, position, department):
        self.id = id
        self.name = name
        self.surname = surname
        self.age = age
        self.gender = gender
        self.position = position
        self.department = department
        