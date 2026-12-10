class Planet:
    def __init__(self, name, planet_type, star):
        if not isinstance(name,str) or not isinstance(planet_type,str) or not isinstance(star,str):
            raise TypeError ("name, planet type, and star must be strings")

        if name == "" or planet_type == "" or star == "":
            raise ValueError ("name, planet_type, and star must be non-empty strings")

        self.name = name
        self.planet_type = planet_type
        self.star = star

    def orbit(self):
        return f"{self.name} is orbiting around {self.star}..."

    def __str__(self):
        return f"Planet: {self.name} | Type: {self.planet_type} | Star: {self.star}"
     
planet_1 = Planet("Bforeva","Gas giant","Boweezy")
planet_2 = Planet("Earth","Terrestial","Sun")
planet_3 = Planet("Saturn","Gas giant","sun")

#Output:
# Planet: Bforeva | Type: Gas giant | Star: Boweezy
# Planet: Earth | Type: Terrestial | Star: Sun
# Planet: Saturn | Type: Gas giant | Star: sun
# Bforeva is orbiting around Boweezy...
# Earth is orbiting around Sun...
# Saturn is orbiting around sun...

print(planet_1)
print(planet_2)
print(planet_3)

print(planet_1.orbit())
print(planet_2.orbit())
print(planet_3.orbit())

#Alternative shorter and cleaner route using Python's all function:
class Planet:
    def __init__(self, name, planet_type, star):
        if not all(isinstance(arg, str) for arg in (name, planet_type, star)):
            raise TypeError("name, planet type, and star must be strings")
        
        if not all((name, planet_type, star)):
            raise ValueError("name, planet_type, and star must be non-empty strings")

        self.name = name
        self.planet_type = planet_type
        self.star = star

    def orbit(self):
        return f"{self.name} is orbiting around {self.star}...."

    def __str__(self):
        return f"Planet: {self.name} | Type: {self.planet_type} | Star: {self.star}"


planet_1 = Planet("Earth", "terrestrial", "Sun")
planet_2 = Planet("Jupiter", "gas giant", "Sun")
planet_3 = Planet("Proxima Centauri b", "exoplanet", "Proxima Centauri")

print(planet_1)
print(planet_2)
print(planet_3)

print(planet_1.orbit())
print(planet_2.orbit())
print(planet_3.orbit())

#Output:
# Planet: Earth | Type: terrestial | Star: Sun
# Planet: Jupiter | Type: gas giant | Star: Sun
# Planet: Proxima Centauri b | Type: exoplanet | Star: Proxima Centauri
# Earth is orbiting around Sun...
# Jupiter is orbiting around Sun...
# Proxima Centauri is orbiting around Proxima Centauri...
