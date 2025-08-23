class Employee:
    def __init__(self, name, position, salary, ID):
        self.name = name #Publico porque todos pueden verlo
        self.position = position #Publica porque también es un parametro del cual no hay problema si "alguine más lo ve"
        self.__salary = salary #Privada porque no todos deberian de ver el salari
        self.__ID = ID #Privada porque podria ser una clave unica para todos
    #GETTERS
    def get_salary(self): return self.__salary
    def get_ID(self): return self.__ID
    #SETTERS
    def set_salary(self, salary):
        if salary > 0:self.__salary = salary
        else: print("Entrada no valida")

    def set_ID(self, ID):
        if ID != '': self.__ID = ID
        else: print("Entrada no valida")


class Departament:
    def __init__(self, name, ID, employeers):
        self.name = name #Es algo que todos pueden ver y no hay problema
        self.__ID = ID #Privada porque podria ser una clave unica para todos
        self.__employeers = employeers  #Privada para que las personas no puedan manipularla
    #Getter
    def get_ID(self): return self.__ID
    def get_employeers(self): return self.__employeers
    #SETTERS
    def set_ID(self, ID):
        if ID != '': self.__ID = ID
        else: print("Entrada no valida")
    def set_employeers(self, employeers): self.__employeers = employeers

class Company:
    def __init__(self, name, register_number, departaments):
        self.name = name
        self.__register_number = register_number #Es un parametro que es recomendable que no todos lo sepan
        self.__departaments = departaments #Privada para que las personas no puedan manipularla

    # Getter
    def get_register_number(self): return self.__register_number
    def get_departaments(self): return self.__departaments

    # SETTERS
    def set_register_number(self, register_number):
        if register_number != '': self.__register_number = register_number
        else: print("Entrada no valida")

    def set_departaments(self, departaments): self.__departaments = departaments


