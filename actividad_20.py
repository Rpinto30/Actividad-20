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

    def show_inf(self): print(self.name, self.position)

class Departament:
    def __init__(self, name, ID):
        self.name = name #Es algo que todos pueden ver y no hay problema
        self.__ID = ID #Privada porque podria ser una clave unica para todos
        self.__employeers = {}  #Privada para que las personas no puedan manipularla
    #Getter
    def get_ID(self): return self.__ID
    def get_employeers(self): return self.__employeers
    #SETTERS
    def set_ID(self, ID):
        if ID != '': self.__ID = ID
        else: print("Entrada no valida")
    def set_employeers(self, employeers): self.__employeers = employeers

    def show_inf(self):
        print(self.name, self.__ID, self.__employeers)

    def add_empleado(self, empleado): self.__employeers[empleado.get_ID()] = empleado

class Company:
    def __init__(self, name, register_number):
        self.name = name
        self.__register_number = register_number #Es un parametro que es recomendable que no todos lo sepan
        self.__departaments = {} #Privada para que las personas no puedan manipularla

    # Getter
    def get_register_number(self): return self.__register_number
    def get_departaments(self): return self.__departaments

    # SETTERS
    def set_register_number(self, register_number):
        if register_number != '': self.__register_number = register_number
        else: print("Entrada no valida")

    def add_departamento(self, depart):
        self.__departaments[depart.get_ID()] = depart

    def show_departaments(self):
        for num,dep in enumerate(self.__departaments.values(),1):
            print(f"{num}) ", end='')
            dep.show_inf()

empleados = [Employee("Carlos", 'Administrador', 500, 'A8F7D'), Employee('Jose', 'Programador',999999, 'DF681A')]
departamentos = [Departament('Departamento1', 'A98D0C5'), Departament('Departamento2', 'CA7815')]

company = Company('Juegos bonitos', '236551126')

company.add_departamento(departamentos[0])
company.add_departamento(departamentos[1])

departamentos[0].add_empleado(empleados[1])
departamentos[1].add_empleado(empleados[0])


for num, i in enumerate(empleados, 1):
    print(f"{num}) ", end='')
    i.show_inf()
print()
company.show_departaments()
