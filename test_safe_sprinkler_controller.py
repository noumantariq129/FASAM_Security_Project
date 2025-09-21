# test_safe_sprinkler_controller.py
import unittest
from unittest.mock import Mock, patch
from safe_sprinkler_controller import SafeSprinklerController
from occupancy_service import OccupancyService

class TestSafeSprinklerController(unittest.TestCase):

    def setUp(self):
        # Create a mock occupancy service for most tests
        self.mock_occupancy_service = Mock()
        self.controller = SafeSprinklerController(self.mock_occupancy_service)
        
        # For testing the actual integration, we can use the real service too
        self.real_service_controller = SafeSprinklerController(OccupancyService())

    # Test 1: Success
    def test_activate_sprinklers_success(self):
        """Test successful activation: fire confirmed, zone unoccupied."""
        self.mock_occupancy_service.is_zone_occupied.return_value = False
        result = self.controller.activate_sprinklers(2, True) # Use zone 2 for unoccupied
        self.assertEqual(result['status'], 'success')
        self.assertIn('Sprinklers activated in zone 2', result['message'])

    # Test 2: Abort - Occupied
    def test_activate_sprinklers_abort_occupied(self):
        """Test activation is aborted when zone is occupied."""
        self.mock_occupancy_service.is_zone_occupied.return_value = True
        result = self.controller.activate_sprinklers(1, True) # Use zone 1 for occupied
        self.assertEqual(result['status'], 'aborted')
        self.assertEqual(result['reason'], 'Zone is occupied. Cannot activate sprinklers.')

    # Test 3: Abort - Fire not confirmed
    def test_activate_sprinklers_abort_fire_not_confirmed(self):
        """Test activation is aborted when fire is not confirmed."""
        result = self.controller.activate_sprinklers(2, False)
        self.assertEqual(result['status'], 'aborted')
        self.assertEqual(result['reason'], 'Fire not confirmed.')
        self.mock_occupancy_service.is_zone_occupied.assert_not_called() # Important!

    # Test 4: Invalid Input
    def test_activate_sprinklers_invalid_zone_id(self):
        """Test that invalid zone ID raises a ValueError."""
        with self.assertRaises(ValueError):
            self.controller.activate_sprinklers("invalid_id", True)
        with self.assertRaises(ValueError):
            self.controller.activate_sprinklers(-1, True)

    # Test 5: Invalid Input - Boolean
    def test_activate_sprinklers_invalid_bool(self):
        """Test that non-boolean fire confirmation raises a TypeError."""
        with self.assertRaises(TypeError):
            self.controller.activate_sprinklers(2, "yes")

    # Test 6: Hardware Failure
    def test_activate_sprinklers_communication_failure(self):
        """Test graceful handling of a hardware communication failure."""
        self.mock_occupancy_service.is_zone_occupied.return_value = False
        # We test the internal method _send_hardware_signal by giving it a zone that will cause a failure
        result = self.controller.activate_sprinklers(999, True) # Zone 999 simulates failure
        self.assertEqual(result['status'], 'error')
        self.assertIn('Communication failure', result['reason'])

    # Test 7: Integration Test with Real Service
    def test_with_real_occupancy_service(self):
        """Test the controller with the real occupancy service (integration test)."""
        # Test an unoccupied zone (2) should work
        result = self.real_service_controller.activate_sprinklers(2, True)
        self.assertEqual(result['status'], 'success')
        
        # Test an occupied zone (1) should abort
        result = self.real_service_controller.activate_sprinklers(1, True)
        self.assertEqual(result['status'], 'aborted')
        
        # Test a non-existent zone should return a configuration error
        result = self.real_service_controller.activate_sprinklers(99, True)
        self.assertEqual(result['status'], 'error')
        self.assertIn('Zone configuration error', result['reason'])

if __name__ == '__main__':
    print("Running Unit Tests for FASAM Sprinkler Controller...")
    unittest.main(verbosity=2) # verbosity=2 shows more details