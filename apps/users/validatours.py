import re 
from rest_framework.exceptions import ValidationError

def validate_kyrgyz_phone(value):
    if not re.match(r'^\+996\d{9}$', value):
        raise ValidationError('Неверный формат номера телефона. Ожидается формат: +996XXXXXXXXX')