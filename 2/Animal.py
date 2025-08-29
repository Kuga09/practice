class Animal:
    def __init__(self, name, age, species):
        self.name = name
        self.age = age
        self.species = species

    def make_sound(self):
        print("Издает звук")

    def show_info(self):
        print(f"Имя: {self.name}")
        print(f"Возраст: {self.age}")
        print(f"Вид: {self.species}")


class Dog(Animal):
    def __init__(self, name, age, breed, is_guarding=False):
        super().__init__(name, age, "Собака")
        self.breed = breed
        self.is_guarding = is_guarding

    def make_sound(self):
        print("Гав-гав!")

    def show_info(self):
        super().show_info()
        print(f"Порода: {self.breed}")
        status = "активна" if self.is_guarding else "неактивна"
        print(f"Охрана: {status}")

    def toggle_guard(self):
        self.is_guarding = not self.is_guarding
        status = "активна" if self.is_guarding else "неактивна"
        print(f"Защита {status}")

