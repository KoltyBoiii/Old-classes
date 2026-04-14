class Pet:
    
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def __str__(self)->str:
        return f"Pet Information:\n\tName: {self.name}\n\tAge: {self.age}"
    
    def make_noise(self):
        print(f"{self.name} makes a generic pet noise")
    


class Cat(Pet):

    def __init__(self, name: str = "Unknown name", age: int = 0, color: str = 'Unknown color'):
        super().__init__(name, age)
        self.color = color

    def __str__(self)->str:
        return f"{super().__str__()}\n\tCat color: {self.color}"
    
class Dog(Pet):

    def __init__(self, name: str = "Unknown name", age: int = 0, breed: str = 'Unknown breed'):
        super().__init__(name, age)
        self.breed = breed

    def __str__(self)->str:
        return f"Pet Information:\n\tName: {self.name}\n\tAge: {self.age}\n\tDog breed: {self.breed}"

    def make_noise_twice(self):
        super().make_noise()
        super().make_noise()
# test code:
def test_pet_lab_part1():
    # all of the following four instantiations should work
    c1 = Cat()
    c2 = Cat("c2")
    c3 = Cat("c3", 10)
    c4 = Cat("c4", 10, "Calico")
    # Confirm types
    assert issubclass(Cat, Pet), "Cat should be a subclass of Pet, and it isn't"
    assert isinstance(c1, Pet), "Every Cat should also be a Pet object, and it is not"
    # Confirm values properly assigned
    assert c1.name == "Unknown name", "Default name for Cat not initialized correctly"
    assert c1.age == 0, "Default age for Cat not initialized correctly"
    assert c1.color == "Unknown color", "Default color for Cat not initialized correctly"
    assert c4.name == "c4", "Cat name not initialized correctly"
    assert c4.age == 10, "Cat age not initialized correctly"
    assert c4.color == "Calico", "Cat color not initialized correctly"
    # Confirm correct output
    assert c1.__str__() == "Pet Information:\n\tName: Unknown name\n\tAge: 0\n\tCat color: Unknown color", "Output for Cat information is not correct"
    assert c4.__str__() == "Pet Information:\n\tName: c4\n\tAge: 10\n\tCat color: Calico", "Output for Cat information is not correct"
    # all of the following four instantiations should work
    d1 = Dog()
    d2 = Dog("d2")
    d3 = Dog("d3", 10)
    d4 = Dog("d4", 10, "Mixed")
    # Confirm types
    assert issubclass(Dog, Pet), "Dog should be a subclass of Pet, and it isn't"
    assert isinstance(d1, Dog), "Every Dog should also be a Pet object, and it is not"
    # Confirm values properly assigned
    assert d1.name == "Unknown name", "Default name for Dog not initialized correctly"
    assert d1.age == 0, "Default age for Dog not initialized correctly"
    assert d1.breed == "Unknown breed", "Default breed for Dog not initialized correctly"
    assert d4.name == "d4", "Dog name not initialized correctly"
    assert d4.age == 10, "Dog age not initialized correctly"
    assert d4.breed == "Mixed", "Dog breed not initialized correctly"
    # Confirm correct output
    assert d1.__str__() == "Pet Information:\n\tName: Unknown name\n\tAge: 0\n\tDog breed: Unknown breed", "Output for Dog information is not correct, d1"
    assert d4.__str__() == "Pet Information:\n\tName: d4\n\tAge: 10\n\tDog breed: Mixed", "Output for Dog information is not correct, d4"
    print("All tests passed.")


def main():
    cat = Cat('Bill', 22, 'Orange')
    print(cat)
    dog = Dog('Snoopy', 72, 'Beagle')
    print(dog)
    test_pet_lab_part1()





if __name__ == "__main__":
    main()


