# Hammurabi

Hammurabi is a console simulation game where you rule Sumeria for 4 years. Each year, you must decide how much land to buy or sell, how much grain to feed your people, and how many acres to plant. Your goal is to keep your population alive and thriving while managing resources wisely.

## How to Play
- Each year, you will be shown the current status: population, acres, grain in stock, and land price.
- You decide:
  - How many acres to buy or sell (land price changes each year)
  - How much grain to feed your people (each person needs 20 units/year)
  - How many acres to plant (each acre needs 1 unit of grain, each person can farm up to 10 acres)
- Random events:
  - Land price changes each year (17-26 units/acre)
  - Harvest yield per acre is random (1-6 units)
  - Rats may eat 10-30% of your grain
  - Immigration if no one starved
- If more than 45% of your people starve in a year, you are overthrown and the game ends.
- The game ends after 4 years or if your population, land, or grain drops below 1.

## Example Turn
```
Year: 1
Population: 100
Acres owned: 1000
Grain in stock: 2800
Land price: 20 units/acre
How many acres do you want to buy? 50
How many acres do you want to sell? 0
How many units of grain to feed your people? 2000
How many acres do you want to plant with grain? 900
```

## Non-functional Requirements
- Layered architecture solution with Repository, Controller, and UI
- Program does not crash regardless of user input
- Specification and unit tests for core functions

---

### Assignment Text (Refined)
You are Hammurabi, ruler of Sumeria for 4 years. Each year, decide how much land to buy/sell, how much grain to feed your people, and how many acres to plant. Land price, harvest, rats, and immigration are random. If too many people starve, you are overthrown. The game ends after 4 years or if you fail as ruler. See the assignment sheet for full details and examples.
