import math
from typing import Tuple, List

def haversine_distance(coord1: Tuple[float, float], 
                       coord2: Tuple[float, float]) -> float:
    R = 6371  
    lat1, lon1 = map(math.radians, coord1)
    lat2, lon2 = map(math.radians, coord2)
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = math.sin(dlat/2)**2 + math.cos(lat1)*math.cos(lat2)*math.sin(dlon/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
    return R * c

class ETAModule:
    def __init__(self, avg_speed_kmph=30):
        self.avg_speed = avg_speed_kmph

    def rider_selection_time(self, available_riders: int) -> float:
        if available_riders <= 0:
            return 10  
        return max(2, 8 / available_riders)

    def delivery_time(self, restaurant_loc, customer_loc) -> float:
        distance = haversine_distance(restaurant_loc, customer_loc)
        time_hours = distance / self.avg_speed
        return time_hours * 60

    def find_nearest_outlet(self, outlets: List[Tuple[float, float]], 
                            customer_loc: Tuple[float, float]) -> Tuple[Tuple[float, float], float]:
        min_distance = float('inf')
        nearest = None
        for outlet in outlets:
            distance = haversine_distance(outlet, customer_loc)
            if distance < min_distance:
                min_distance = distance
                nearest = outlet

        return nearest, min_distance
    def calculate_eta(self,
                      available_riders: int,
                      predicted_kpt: float,
                      outlets: List[Tuple[float, float]],
                      customer_loc: Tuple[float, float]):

        nearest_outlet, distance = self.find_nearest_outlet(outlets, customer_loc)
        rider_time = self.rider_selection_time(available_riders)
        prep_time = predicted_kpt
        delivery_time = self.delivery_time(nearest_outlet, customer_loc)
        first_phase = max(rider_time, prep_time)
        total_eta = first_phase + delivery_time
        return {
            "nearest_outlet": nearest_outlet,
            "distance_km": round(distance, 2),
            "rider_time": round(rider_time, 2),
            "prep_time": prep_time,
            "delivery_time": round(delivery_time, 2),
            "total_eta": round(total_eta, 2)
        }
        
if __name__ == "__main__":
    eta_system = ETAModule(avg_speed_kmph=35)
    num_outlets = int(input("Enter number of restaurant outlets: "))
    outlets = []
    for i in range(num_outlets):
        print(f"\nOutlet {i+1}")
        lat = float(input("Latitude: "))
        lon = float(input("Longitude: "))
        outlets.append((lat, lon))
    print("\nEnter Customer Location:")
    customer_lat = float(input("Customer Latitude: "))
    customer_lon = float(input("Customer Longitude: "))
    customer_loc = (customer_lat, customer_lon)
    available_riders = int(input("\nAvailable Riders: "))
    predicted_kpt = float(input("Predicted KPT (minutes): "))
    result = eta_system.calculate_eta(
        available_riders,
        predicted_kpt,
        outlets,
        customer_loc
    )
    print("\n------ ETA RESULT ------")
    print(f"Nearest Outlet: {result['nearest_outlet']}")
    print(f"Distance: {result['distance_km']} km")
    print(f"Rider Selection Time: {result['rider_time']} minutes")
    print(f"Food Prep Time: {result['prep_time']} minutes")
    print(f"Delivery Time: {result['delivery_time']} minutes")
    print(f"\nFinal ETA: {result['total_eta']} minutes")