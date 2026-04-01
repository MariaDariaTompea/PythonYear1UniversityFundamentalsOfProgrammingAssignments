"""
Fawlty Towers Reservation System
A console application to manage hotel reservations for 2018.
"""

import os
import random
import datetime

ROOMS_FILE = 'rooms.txt'
RESERVATIONS_FILE = 'reservations.txt'

class Room:
    def __init__(self, number, room_type):
        self.number = number
        self.room_type = room_type

    @staticmethod
    def from_line(line):
        number, room_type = line.strip().split(',')
        return Room(number.strip(), room_type.strip())

    def to_line(self):
        return f"{self.number},{self.room_type}"

class Reservation:
    def __init__(self, res_num, family, room_type, guests, arrival, departure, room_number):
        self.res_num = res_num
        self.family = family
        self.room_type = room_type
        self.guests = guests
        self.arrival = arrival
        self.departure = departure
        self.room_number = room_number

    @staticmethod
    def from_line(line):
        parts = line.strip().split(',')
        return Reservation(parts[0], parts[1], parts[2], int(parts[3]), parts[4], parts[5], parts[6])

    def to_line(self):
        return f"{self.res_num},{self.family},{self.room_type},{self.guests},{self.arrival},{self.departure},{self.room_number}"

class FawltyTowers:
    def __init__(self):
        self.rooms = self.load_rooms()
        self.reservations = self.load_reservations()

    def load_rooms(self):
        if not os.path.exists(ROOMS_FILE):
            print('Rooms file missing!')
            return []
        with open(ROOMS_FILE, 'r') as f:
            return [Room.from_line(line) for line in f if line.strip()]

    def load_reservations(self):
        if not os.path.exists(RESERVATIONS_FILE):
            return []
        with open(RESERVATIONS_FILE, 'r') as f:
            return [Reservation.from_line(line) for line in f if line.strip()]

    def save_reservations(self):
        with open(RESERVATIONS_FILE, 'w') as f:
            for r in self.reservations:
                f.write(r.to_line() + '\n')

    def create_reservation(self):
        try:
            family = input('Family name: ').strip()
            if not family:
                print('Error: Family name required.')
                return
            room_type = input('Room type (single/double/family): ').strip()
            guests = int(input('Number of guests: '))
            if guests < 1 or guests > 4:
                print('Error: Guests must be 1-4.')
                return
            arrival = input('Arrival date (dd.mm): ').strip()
            departure = input('Departure date (dd.mm): ').strip()
            # Find available room
            available = self.find_available_room(room_type, arrival, departure)
            if not available:
                print('No available rooms of that type for those dates.')
                return
            res_num = self.generate_res_num()
            reservation = Reservation(res_num, family, room_type, guests, arrival, departure, available.number)
            self.reservations.append(reservation)
            self.save_reservations()
            print(f'Reservation created! Number: {res_num}, Room: {available.number}')
        except Exception as e:
            print('Error creating reservation.')

    def find_available_room(self, room_type, arrival, departure):
        # Find a room of the given type not reserved for the given dates
        for room in self.rooms:
            if room.room_type != room_type:
                continue
            overlap = False
            for r in self.reservations:
                if r.room_number == room.number and self.dates_overlap(arrival, departure, r.arrival, r.departure):
                    overlap = True
                    break
            if not overlap:
                return room
        return None

    def dates_overlap(self, a1, d1, a2, d2):
        # Dates in dd.mm format
        a1 = datetime.datetime.strptime(a1, '%d.%m')
        d1 = datetime.datetime.strptime(d1, '%d.%m')
        a2 = datetime.datetime.strptime(a2, '%d.%m')
        d2 = datetime.datetime.strptime(d2, '%d.%m')
        return not (d1 <= a2 or d2 <= a1)

    def generate_res_num(self):
        while True:
            num = str(random.randint(1000, 9999))
            if all(r.res_num != num for r in self.reservations):
                return num

    def delete_reservation(self):
        num = input('Reservation number to delete: ').strip()
        for i, r in enumerate(self.reservations):
            if r.res_num == num:
                del self.reservations[i]
                self.save_reservations()
                print('Reservation deleted.')
                return
        print('Reservation not found.')

    def show_available(self):
        try:
            interval = input('Enter interval (dd.mm-dd.mm): ').strip()
            a, d = interval.split('-')
            print('Available rooms:')
            for room in self.rooms:
                if self.find_available_room(room.room_type, a, d):
                    print(f'{room.number} ({room.room_type})')
        except Exception:
            print('Invalid interval format.')

    def run(self):
        print('Fawlty Towers Reservation System')
        print('Commands: create, delete, available, exit')
        while True:
            cmd = input('> ').strip().lower()
            if cmd == 'create':
                self.create_reservation()
            elif cmd == 'delete':
                self.delete_reservation()
            elif cmd == 'available':
                self.show_available()
            elif cmd == 'exit':
                print('Goodbye!')
                break
            else:
                print('Unknown command.')

if __name__ == '__main__':
    FawltyTowers().run()
