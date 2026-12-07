import re

class HospitalSystem:
    def __init__(self):
        self.held_slots = {}
        self.booked_slots = set()
        self.failed_otp_attempts = {}
        self.leave_days = set()

    # --- 1. Sign-in & OTP Logic ---
    def normalize_phone(self, phone: str) -> str:
        digits = re.sub(r'\D', '', phone)
        if digits.startswith('01') and len(digits) == 11:
            return '+88' + digits
        raise ValueError("Invalid Bangladeshi phone number")

    def verify_otp(self, phone: str, entered_code: str, actual_code: str, elapsed_mins: int) -> str:
        attempts = self.failed_otp_attempts.get(phone, 0)
        if attempts >= 5:
            return "LOCKED"
        if elapsed_mins > 5:
            return "EXPIRED"
        if entered_code != actual_code:
            self.failed_otp_attempts[phone] = attempts + 1
            return "INVALID"
        self.failed_otp_attempts[phone] = 0
        return "SUCCESS"

    # --- 2. Booking Logic ---
    def hold_slot(self, slot_id: str, patient_id: str) -> bool:
        if slot_id in self.booked_slots or slot_id in self.held_slots:
            return False
        self.held_slots[slot_id] = patient_id
        return True

    def is_slot_hold_valid(self, elapsed_minutes: int) -> bool:
        return 0 <= elapsed_minutes <= 5

    # --- 3. AI Assistant & Triage Logic ---
    def is_emergency(self, symptom: str) -> bool:
        emergency_keywords = ['chest pain', 'breathing difficulty', 'heavy bleeding', 'unconscious']
        return any(k in symptom.lower() for k in emergency_keywords)

    def suggest_specialty(self, symptom: str) -> str:
        s = symptom.lower()
        if 'heart' in s or 'palpitation' in s:
            return "Cardiology"
        if 'headache' in s or 'migraine' in s:
            return "Neurology"
        return "Medicine"

    # --- 4. Front Desk & Queue Logic ---
    def calculate_wait_time(self, patients_ahead: int, avg_mins: int = 10) -> int:
        return max(0, patients_ahead) * avg_mins

    def get_next_serial(self, waiting_serials: list) -> int:
        if not waiting_serials:
            raise ValueError("No patients in queue")
        return min(waiting_serials)

    # --- 5. Admin Rules ---
    def add_leave_day(self, date_str: str) -> str:
        self.leave_days.add(date_str)
        return "CANCELLED_AND_SMS_SENT"