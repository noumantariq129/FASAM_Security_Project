from occupancy_service import OccupancyService

# Simulate functions for logging and notification
def log_error(message):
    print(f"LOG_ERROR: {message}")

def notify_operator(message):
    print(f"OPERATOR_ALERT: {message}")

class SafeSprinklerController:
    def __init__(self, occupancy_service):
        self.occupancy_service = occupancy_service

    def activate_sprinklers(self, zone_id: int, is_fire_confirmed: bool) -> dict:
        """
        Safely attempts to activate sprinklers in a given zone.
        Returns a status dictionary for clear feedback.
        """
        # CHECK 1: INPUT VALIDATION (The First Gatekeeper)
        if not isinstance(zone_id, int) or zone_id < 0:
            raise ValueError(f"Invalid zone ID: {zone_id}. Must be a positive integer.")
        if not isinstance(is_fire_confirmed, bool):
            raise TypeError("is_fire_confirmed must be a boolean value.")

        # CHECK 2: SAFETY LOGIC - Is activation safe?
        if not is_fire_confirmed:
            return {"status": "aborted", "reason": "Fire not confirmed."}

        # CHECK 3: SAFETY LOGIC - Is the zone occupied?
        try:
            if self.occupancy_service.is_zone_occupied(zone_id):
                return {"status": "aborted", "reason": "Zone is occupied. Cannot activate sprinklers."}
        except ValueError as e:
            # Handle case where the zone ID is valid but not in the system
            return {"status": "error", "reason": f"Zone configuration error: {e}"}

        # CHECK 4: RISKY OPERATION in a Try-Except block (The Safety Net)
        try:
            self._send_hardware_signal(zone_id, "ON")
            return {"status": "success", "message": f"Sprinklers activated in zone {zone_id}."}

        except ConnectionError as e:
            log_error(f"Hardware communication failed for zone {zone_id}: {e}")
            notify_operator(f"CRITICAL: Sprinkler activation failed in zone {zone_id}. Manual check required.")
            return {"status": "error", "reason": "Communication failure with hardware."}

    def _send_hardware_signal(self, zone_id, command):
        # Simulates the low-level, risky call to hardware
        # Let's simulate a failure if we try to activate zone 999
        if zone_id == 999:
            raise ConnectionError("Hardware interface not responding.")
        # ... actual hardware communication code would be here ...
        print(f"DEBUG: Signal successfully sent: Zone {zone_id} - {command}")