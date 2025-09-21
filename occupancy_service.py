# occupancy_service.py
# A mock service to simulate checking if a zone is occupied.
class OccupancyService:
    def is_zone_occupied(self, zone_id):
        """
        Simulates checking a database or sensor to see if a zone is occupied.
        For testing, we'll say:
        - Zone 1 is occupied.
        - Zone 2 is unoccupied.
        - Any other zone raises a ValueError to simulate an error.
        """
        if zone_id == 1:
            return True  # Zone is occupied
        elif zone_id == 2:
            return False # Zone is unoccupied
        else:
            raise ValueError(f"Zone {zone_id} does not exist in the database.")