import re
from datetime import datetime

class UserValidation:

    @staticmethod
    def validate_email(email: str) -> bool:
        if not isinstance(email, str): return False
        pattern = r'^[\w\.-]+@[\w\.-]+\.[a-zA-Z]{2,}$'
        return bool(re.fullmatch(pattern, email))

    @staticmethod
    def validate_username(username: str) -> bool:
        if not isinstance(username, str): return False
        pattern = r'^[a-zA-Z0-9_]{3,20}$'
        return bool(re.fullmatch(pattern, username))

    @staticmethod
    def validate_phone_number(phone: str) -> bool:
        if not isinstance(phone, str): return False
        pattern = r'^(01[0125]\d{8}|201[0125]\d{8})$'
        return bool(re.fullmatch(pattern, phone))

    @staticmethod
    def validate_national_id(national_id: str) -> bool:
        if not isinstance(national_id, str) or not re.fullmatch(r'\d{14}', national_id):
            return False

        century = national_id[0]
        year = int(national_id[1:3])
        month = int(national_id[3:5])
        day = int(national_id[5:7])
        gov_code = int(national_id[7:9])

        if century not in ['2', '3']:
            return False
        if not (1 <= month <= 12):
            return False
        if not (1 <= day <= 31):
            return False
        if not (1 <= gov_code <= 88):
            return False

        return True
