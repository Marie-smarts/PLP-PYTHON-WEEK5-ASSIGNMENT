class Superhero:
    def __init__(self, name, power, city):
        self.name = name
        self.power = power
        self.city = city

    def introduce(self):
        print(f"Hi, I’m {self.name} 👋. I protect {self.city} using my {self.power}!")

    def save_day(self):
        print(f"{self.name} is saving the day with {self.power}! 💥")


# Inheritance layer ✨
class TechHero(Superhero):
    def __init__(self, name, power, city, gadget):
        super().__init__(name, power, city)
        self.gadget = gadget

    def use_gadget(self):
        print(f"{self.name} whips out her {self.gadget}! 🔧💻")


# Vanessa’s superhero alter ego 🌟
vanessa = TechHero("Vanessa", "Super Intelligence 🧠", "Nairobi", "Smartwatch of Destiny ⌚")

vanessa.introduce()
vanessa.save_day()
vanessa.use_gadget()
