import random

class DigitalVault:
    def __init__(self,value):
        self.__secret_value=value
        self.__result=0

    def __process_data(self):
        operation_type = random.randint(1, 3)
        if operation_type==1:
            self.__result=self.__secret_value*random.uniform(1.1, 2.5)
        elif operation_type==2:
            self.__result=self.__secret_value+random.randint(50, 500)
        else:
            self.__result=self.__secret_value ** 1.5

    def show_calculation(self):
        self.__process_data()
        print(f"Calculation Result: {self.__result}")
my_vault = DigitalVault(150)
my_vault.show_calculation()

#DO NOT PRINT my_vault.__secret_value! (im joking cuz the launch will be view only since i didnt knew what to do so this might be bad...) this code was done by M.Pudliak;)
