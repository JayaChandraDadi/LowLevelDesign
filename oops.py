from abc import ABC,abstractmethod
class Vehicle:
    def __init__(self,licence_plate):
        self.liscence_plate = licence_plate
    
class Bike(Vehicle):
    def __init__(self,licence_plate):
        super().__init__(licence_plate)
        self.vehicle_type = "Bike"

class Car(Vehicle):
    def __init__(self,licence_plate):
        super().__init__(licence_plate)
        self.vehicle_type = "Car"

class Truck(Vehicle):
    def __init__(self,licence_plate):
        super().__init__(licence_plate)
        self.vehicle_type = "Truck"
class ParkingSpot(ABC):
    def __init__(self,spot_id):
        self.spot_id = spot_id
        self._is_avaliable = True
        self.parked_vehicle = None
    @abstractmethod
    def can_fit_vehicle(self,vehicle):
        pass

    def park(self,vehicle):
        if not self._is_avaliable:
            return False
        
        if not self.can_fit_vehicle(vehicle):
            return False
        
        self.parked_vehicle = vehicle
        self._is_avaliable = False
        return True
    
    def unpark(self):
        self.parked_vehicle = None
        self._is_avaliable = True

    def is_spot_avalible(self):
        return self._is_avaliable
    
    def get_parked_vehicle(self):
        return self.parked_vehicle

class BikeSpot(ParkingSpot):
    def can_fit_vehicle(self,vehicle):
        if vehicle.vehicle_type in ["Bike"]:
            return True
        return False

class CompactSpot(ParkingSpot):
    def can_fit_vehicle(self,vehicle):
        if vehicle.vehicle_type in ["Bike","Car"]:
            return True
        return False

class LargeSpot(ParkingSpot):
    def can_fit_vehicle(self,vehicle):
        if vehicle.vehicle_type in ["Bike","Car","Truck"]:
            return True
        return False

bike = Bike("Bike-23-45")
print(bike.vehicle_type)
car = Car("car-12-14")
bike_spot = BikeSpot("B1")
print(bike_spot.park(car))
car_spot = CompactSpot("C1")
print(car_spot.park(car))
print(car_spot.unpark())
print(car_spot.park(car))
print(car_spot._is_avaliable)
print(car_spot.is_spot_avalible())
print(car_spot.get_parked_vehicle().vehicle_type)
