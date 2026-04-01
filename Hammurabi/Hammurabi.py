"""
Hammurabi
Console simulation game: Rule Sumeria for 4 years, manage land, grain, and population.
"""
import random

class HammurabiGame:
    def __init__(self):
        self.year = 1
        self.population = 100
        self.acres = 1000
        self.grain = 2800
        self.land_price = random.randint(17, 26)
        self.starved = 0
        self.immigrants = 0
        self.harvest = 0
        self.rats_ate = 0
        self.game_over = False

    def print_status(self):
        print(f"\nYear: {self.year}")
        print(f"Population: {self.population}")
        print(f"Acres owned: {self.acres}")
        print(f"Grain in stock: {self.grain}")
        print(f"Land price: {self.land_price} units/acre")

    def ask_actions(self):
        while True:
            try:
                buy = int(input(f"How many acres do you want to buy? (0 to skip) "))
                if buy * self.land_price > self.grain or buy < 0:
                    print("Not enough grain or invalid input.")
                    continue
                break
            except ValueError:
                print("Invalid input.")
        self.acres += buy
        self.grain -= buy * self.land_price
        while True:
            try:
                sell = int(input(f"How many acres do you want to sell? (0 to skip) "))
                if sell > self.acres or sell < 0:
                    print("You don't have that many acres.")
                    continue
                break
            except ValueError:
                print("Invalid input.")
        self.acres -= sell
        self.grain += sell * self.land_price
        while True:
            try:
                feed = int(input(f"How many units of grain to feed your people? "))
                if feed > self.grain or feed < 0:
                    print("Not enough grain or invalid input.")
                    continue
                break
            except ValueError:
                print("Invalid input.")
        self.grain -= feed
        while True:
            try:
                plant = int(input(f"How many acres do you want to plant with grain? "))
                if plant > self.acres or plant > self.population * 10 or plant < 0 or plant > self.grain:
                    print("Invalid number of acres to plant.")
                    continue
                break
            except ValueError:
                print("Invalid input.")
        self.grain -= plant
        return buy, sell, feed, plant

    def resolve_year(self, feed, plant):
        # Starvation
        people_fed = feed // 20
        self.starved = max(0, self.population - people_fed)
        if self.starved > 0.45 * self.population:
            print("Too many people starved! You are overthrown.")
            self.game_over = True
            return
        self.population -= self.starved
        # Immigration
        if self.starved == 0:
            self.immigrants = (20 * self.acres + self.grain) // (100 * self.population) + 1
            self.population += self.immigrants
        else:
            self.immigrants = 0
        # Harvest
        yield_per_acre = random.randint(1, 6)
        self.harvest = plant * yield_per_acre
        self.grain += self.harvest
        # Rats
        if random.random() < 0.4:
            percent = random.randint(10, 30)
            self.rats_ate = self.grain * percent // 100
            self.grain -= self.rats_ate
        else:
            self.rats_ate = 0
        # Land price for next year
        self.land_price = random.randint(17, 26)

    def print_year_end(self):
        print(f"\nYear {self.year} summary:")
        print(f"Starved: {self.starved}")
        print(f"Immigrants: {self.immigrants}")
        print(f"Harvest: {self.harvest}")
        print(f"Rats ate: {self.rats_ate}")
        print(f"Grain in stock: {self.grain}")
        print(f"Population: {self.population}")
        print(f"Acres owned: {self.acres}")

    def check_game_over(self):
        if self.population < 1 or self.acres < 1 or self.grain < 0:
            print("GAME OVER. You did not do well as ruler.")
            self.game_over = True
        if self.year == 4:
            print("Your 4-year term is over!")
            print(f"Final population: {self.population}")
            print(f"Final acres: {self.acres}")
            print(f"Final grain: {self.grain}")
            self.game_over = True

    def play(self):
        print("Welcome, Hammurabi! Rule Sumeria wisely for 4 years.")
        while not self.game_over:
            self.print_status()
            buy, sell, feed, plant = self.ask_actions()
            self.resolve_year(feed, plant)
            self.print_year_end()
            self.check_game_over()
            self.year += 1

if __name__ == '__main__':
    HammurabiGame().play()
