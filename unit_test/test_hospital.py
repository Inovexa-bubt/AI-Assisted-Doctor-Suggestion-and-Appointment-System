import unittest
from hospital_logic import HospitalSystem

# 1. Sign-in Module Tests
class Test01_SignIn(unittest.TestCase):
    def setUp(self):
        self.hospital = HospitalSystem()

    def test_01_register_phone(self):
        """registers a new Bangladeshi phone number properly"""
        self.assertEqual(self.hospital.normalize_phone("01712345678"), "+8801712345678")

    def test_02_lockout_after_five_wrong_codes(self):
        """locks out after five wrong OTP codes"""
        for _ in range(5):
            self.hospital.verify_otp("01712345678", "0000", "1234", 1)
        self.assertEqual(self.hospital.verify_otp("01712345678", "1234", "1234", 1), "LOCKED")

    def test_03_expire_code_after_five_minutes(self):
        """expires OTP codes after five minutes"""
        self.assertEqual(self.hospital.verify_otp("01712345678", "1234", "1234", 6), "EXPIRED")


# 2. Booking Module Tests
class Test02_Booking(unittest.TestCase):
    def setUp(self):
        self.hospital = HospitalSystem()

    def test_01_hold_slot_validity(self):
        """holds a slot for five minutes, refuses after expiry"""
        self.assertTrue(self.hospital.is_slot_hold_valid(4))
        self.assertFalse(self.hospital.is_slot_hold_valid(6))

    def test_02_prevent_double_booking(self):
        """never lets two patients hold the same slot"""
        self.assertTrue(self.hospital.hold_slot("SLOT_10AM", "PATIENT_1"))
        self.assertFalse(self.hospital.hold_slot("SLOT_10AM", "PATIENT_2"))


# 3. AI Assistant Module Tests
class Test03_AIAssistant(unittest.TestCase):
    def setUp(self):
        self.hospital = HospitalSystem()

    def test_01_suggest_specialty(self):
        """suggests the right medical specialty based on symptoms"""
        self.assertEqual(self.hospital.suggest_specialty("Severe headache and migraine"), "Neurology")

    def test_02_emergency_notice(self):
        """returns emergency alert for critical symptoms"""
        self.assertTrue(self.hospital.is_emergency("Patient has chest pain"))
        self.assertFalse(self.hospital.is_emergency("Mild fever"))


# 4. Front Desk and Queue Module Tests
class Test04_FrontDeskAndQueue(unittest.TestCase):
    def setUp(self):
        self.hospital = HospitalSystem()

    def test_01_call_lowest_serial(self):
        """calls the arrived patient with the lowest serial"""
        self.assertEqual(self.hospital.get_next_serial([5, 2, 8, 3]), 2)

    def test_02_calculate_wait_time(self):
        """shows a patient how long until they will be seen"""
        self.assertEqual(self.hospital.calculate_wait_time(3, 10), 30)


# 5. Admin Rules Module Tests
class Test05_AdminRules(unittest.TestCase):
    def setUp(self):
        self.hospital = HospitalSystem()

    def test_01_leave_day_cancels_bookings(self):
        """adding a leave day cancels bookings and sends SMS"""
        self.assertEqual(self.hospital.add_leave_day("2026-12-10"), "CANCELLED_AND_SMS_SENT")


if __name__ == '__main__':
    unittest.main(verbosity=2)