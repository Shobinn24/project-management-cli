"""Input validation utilities."""
import re
from datetime import datetime


def validate_email(email: str) -> bool:
    """
    Validate email format.
    
    Args:
        email: Email address to validate
        
    Returns:
        True if valid, False otherwise
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def validate_date(date_string: str) -> bool:
    """
    Validate date format (YYYY-MM-DD).
    
    Args:
        date_string: Date string to validate
        
    Returns:
        True if valid, False otherwise
    """
    try:
        datetime.strptime(date_string, '%Y-%m-%d')
        return True
    except ValueError:
        return False


def validate_status(status: str, valid_values: list) -> bool:
    """
    Validate status against allowed values.
    
    Args:
        status: Status to validate
        valid_values: List of valid status values
        
    Returns:
        True if valid, False otherwise
    """
    return status in valid_values