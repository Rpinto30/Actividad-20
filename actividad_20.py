class Employee:
    def __init__(self, name, position, salary, ID):
        self.__name = name
        self.__position = position
        self.__salary = salary
        self.__ID = ID
    #GETTERS
    def Get_name(self): return self.__name
    def Get_position(self): return self.__position
    def Get_salary(self): return self.__salary
    def Get_ID(self): return self.__ID
    #SETTERS
    def Set_name(self, name): self.__name = name
    def Set_position(self, position): self.__position = position
    def Set_salary(self, salary): self.__salary = salary
    def Set_ID(self, ID): self.__ID = ID
    
class Departament:
    def __init__(self, name, ID, employeers):
        self.__name = name
        self.__ID = ID
        self.__employeers = employeers
    #Getter
    def Get_name(self): return self.__name
    def Get_ID(self): return self.__ID
    def Get_employeers(self): return self.__employeers
    #SETTERS
    def Set_name(self, name): self.__name = name
    def Set_name(self, ID): self.__ID = ID
    def Set_employeers(self, employeers): self.__employeers = employeers
