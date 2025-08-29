from Animal import Animal, Dog

animal = Animal("Общее животное", 0, "Неизвестный вид")
animal.make_sound()
animal.show_info()

print()  

dog = Dog("Бобик", 4, "Бульдог", False)
dog.make_sound()
dog.show_info()
dog.toggle_guard()
dog.toggle_guard()


