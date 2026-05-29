class Hotel:
    def __init__(self, name, rooms):
        self.name = name
        self.rooms = rooms
        self.booked_rooms = []

    def book_room(self, room_number):
        if room_number in self.rooms and room_number not in self.booked_rooms:
            self.booked_rooms.append(room_number)
            return f"Room {room_number} booked successfully"
        else:
            return f"Room {room_number} is not available"

    def cancel_booking(self, room_number):
        if room_number in self.booked_rooms:
            self.booked_rooms.remove(room_number)
            return f"Room {room_number} cancelled successfully"
        else:
            return f"Room {room_number} is not booked"

    def check_availability(self):
        available_rooms = [room for room in self.rooms if room not in self.booked_rooms]
        return available_rooms


class HotelManager:
    def __init__(self):
        self.hotels = []

    def add_hotel(self, hotel):
        self.hotels.append(hotel)

    def remove_hotel(self, hotel_name):
        for hotel in self.hotels:
            if hotel.name == hotel_name:
                self.hotels.remove(hotel)
                return f"Hotel {hotel_name} removed successfully"
        return f"Hotel {hotel_name} not found"

    def search_hotel(self, hotel_name):
        for hotel in self.hotels:
            if hotel.name == hotel_name:
                return hotel
        return None


def main():
    hotel_manager = HotelManager()

    hotel1 = Hotel("Hotel 1", [1, 2, 3, 4, 5])
    hotel_manager.add_hotel(hotel1)

    hotel2 = Hotel("Hotel 2", [6, 7, 8, 9, 10])
    hotel_manager.add_hotel(hotel2)

    print(hotel1.book_room(1))
    print(hotel1.book_room(1))
    print(hotel1.check_availability())

    print(hotel2.cancel_booking(6))
    print(hotel2.book_room(6))
    print(hotel2.check_availability())

    hotel_name = "Hotel 1"
    hotel = hotel_manager.search_hotel(hotel_name)
    if hotel:
        print(f"Hotel {hotel_name} found")
        print(hotel.check_availability())
    else:
        print(f"Hotel {hotel_name} not found")

    hotel_manager.remove_hotel("Hotel 1")
    hotel = hotel_manager.search_hotel("Hotel 1")
    if hotel:
        print(f"Hotel Hotel 1 found")
    else:
        print(f"Hotel Hotel 1 not found")


if __name__ == "__main__":
    main()