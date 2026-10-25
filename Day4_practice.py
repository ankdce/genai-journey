class Player:
    def __init__(self,name):
        self.name = name
        self.health = 100
        self.inventory = []

    def pick_up(self,item):
        self.inventory.append(item)
        print(f"{self.name} picked up {item}.")    


player = Player("Maya")
player.pick_up("map")

print(player.name)
print(player.health)
print(player.inventory)