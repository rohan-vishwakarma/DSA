class Engine:
    def __init__(self, name):
        self.__name = name

    def getName(self):
        return self.__name

class Car(Engine):

    def __init__(self, car_name, engine_name):
        self.__car_name = car_name
        super().__init__(engine_name)

    def getCarName(self):
        return self.__car_name


car = Car("maruti suzuki", "420 horse power")


class Animal:
    def __init__(self, name):
        self.name = name

    def info(self):
        print("Animal name:", self.name)


class Dog(Animal):
    pass


d = Dog("Buddy")

d.info()      # Inherited method
