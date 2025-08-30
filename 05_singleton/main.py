from singleton import Singleton


object1 = Singleton.get_instance()
object2 = Singleton.get_instance()

if object1 == object2:
    print("same")
else:
    print("diferent")
