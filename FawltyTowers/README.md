# Fawlty Towers Reservation System

This is a console-based application to manage hotel reservations for Fawlty Towers during 2018. The hotel has 10 rooms of various types (single, double, family). Each reservation is uniquely identified and includes guest details, room type, number of guests, and arrival/departure dates.

## Features
- Room and room type information is loaded from a text file at program start.
- Create a reservation by entering guest details, room type, number of guests, and dates. The system assigns a unique 4-digit reservation number and selects an available room.
- Delete a reservation by entering its reservation number.
- Show available rooms for a given date interval.
- Data is saved to and loaded from text files.

## Commands
- `create` — Create a new reservation (prompts for details)
- `delete` — Delete a reservation by number
- `available` — Show available rooms for a date interval
- `exit` — Exit the program

## Data Files
- `rooms.txt` — Contains room numbers and types (at least 10 entries, 2+ types)
- `reservations.txt` — Contains reservations (at least 10 entries initially)

## Example `rooms.txt`
```
101,single
102,single
201,double
202,double
301,family
302,family
401,single
402,double
501,family
502,single
```

## Example `reservations.txt`
```
1234,Smith,family,4,21.05,25.05,301
2345,Johnson,double,2,16.06,19.06,202
... (at least 10 entries)
```

## Non-functional Requirements
- Layered architecture: repository, controller, UI
- Specification and unit tests for repository/controller functions (especially for create/delete)
- Program does not crash regardless of user input

---

### Assignment Text (Refined)
Create a console-based application to manage hotel reservations. The hotel has 10 rooms (single, double, family). Each reservation is uniquely identified and includes guest name, room type, number of guests, and arrival/departure dates. The program loads room and reservation data from files, allows creating and deleting reservations, and shows available rooms for a given interval. See the assignment sheet for full details and examples.
