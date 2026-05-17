import re
from django.core.exceptions import ValidationError
from django.core.validators import validate_email as django_validate_email

def validate_email_array(emails):
    """Validate array of email addresses"""
    if not isinstance(emails, list):
        raise ValidationError('Emails must be provided as an array')
    
    for email in emails:
        try:
            django_validate_email(email)
        except ValidationError:
            raise ValidationError(f'Invalid email format: {email}')
    return emails

def validate_phone_array(phones):
    """Validate array of phone numbers"""
    if not isinstance(phones, list):
        raise ValidationError('Phones must be provided as an array')
    
    phone_pattern = re.compile(r'^\+?1?\d{9,15}$')
    for phone in phones:
        if not phone_pattern.match(phone):
            raise ValidationError(
                f'Invalid phone number: {phone}. Must be in E.164 format (e.g., +1234567890)'
            )
    return phones

def validate_shop_name(name):
    """Validate shop name"""
    if not name or not name.strip():
        raise ValidationError('Shop name cannot be empty')
    if len(name) > 255:
        raise ValidationError('Shop name cannot exceed 255 characters')
    return name.strip()