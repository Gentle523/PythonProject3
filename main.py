class Device:
    def __init__(self,brand,year):
        self.brand=brand
        self.year=year

    def get_device_info(self):
        print(f"Device: {self.brand}, Production Year: {self.year}")

class Warranty:
    def __init__(self, duration, provider):
        self.duration=duration
        self.provider=provider

    def get_warranty_info (self):
        print (f"Warranty: {self.duration} months  by {self.provider}")

class SmartPhone(Device, Warranty):
    def __init__(self,brand,year,duration,provider,os):
        # Using super() for the first parent
        super().__init__(brand,year)
        # Manually calling the second parent
        Warranty.__init__(self,duration,provider)
        self.os=os

    def full_specs(self):
        self.get_device_info()
        self.get_warranty_info()
        print(f"System: {self.os}")

my_phone = SmartPhone("Samsing",2013,24,"Vidifin","Androyed")
my_phone.full_specs()
