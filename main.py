
class Room:
    def __init__(self,id,room_number,price, is_availabe):
        self.id = id
        self.room_number = room_number
        self.price = price
        self.is_availabe = is_availabe
class Standart_Room (Room):
    def __init__(self,capaciti,id,room_number,price, is_availabe):
        self.capaciti = capaciti
        self.id = id
        self.room_number = room_number
        self.price = price
        self.is_availabe = is_availabe
print()


class luxuryRoom (Room):
    def __init__(self,amnities,id,room_number,price, is_availabe):
        self.amnities = amnities
        self.id = id
        self.room_number = room_number
        self.price = price
        self.is_availabe = is_availabe

class Guest:
    def __init__(self, id, name, phone):
        self.id = id
        self.name = name
        self.phone = phone

class Hotel(Guest):
    def __init__(self):
        self.rooms = []
        self.people = []
    def add_room(self,room):
        self.rooms.append(room)
    def register_person(self,people):
        self.people.append(people)
    def book_room(self,room):
        self.rooms.is_avaivable = False
    def look_for_room(self,room):
        pass
    def GETOUT_ROOM(self,room):
        self.room.is_avaivale = True

hotel = Hotel()

room1 = luxuryRoom(2, 1,101, 500,True)
room2 = Standart_Room(["FREE WIFI"],2,201, 1488, False)

hotel.add_room(room1)
hotel.add_room(room2)

hotel.look_for_room(room1)