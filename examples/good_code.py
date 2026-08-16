"""Example of well-written code for testing"""


def calculate_fibonacci(n: int) -> int:
    """
    Calculate the nth Fibonacci number using dynamic programming.

    Args:
        n: The position in the Fibonacci sequence (0-indexed)

    Returns:
        The nth Fibonacci number

    Raises:
        ValueError: If n is negative

    Example:
        >>> calculate_fibonacci(10)
        55
    """
    if n < 0:
        raise ValueError("n must be non-negative")

    if n <= 1:
        return n

    # Use dynamic programming for O(n) time complexity
    prev, curr = 0, 1
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr

    return curr


class DataValidator:
    """
    Validates and sanitizes user input data.

    This class provides methods for validating common data types
    and ensuring data integrity before processing.
    """

    @staticmethod
    def validate_email(email: str) -> bool:
        """
        Validate email format.

        Args:
            email: Email address to validate

        Returns:
            True if valid, False otherwise
        """
        import re
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))

    @staticmethod
    def sanitize_input(user_input: str) -> str:
        """
        Remove potentially dangerous characters from user input.

        Args:
            user_input: Raw user input string

        Returns:
            Sanitized string safe for processing
        """
        # Remove special characters that could be used for injection
        dangerous_chars = ['<', '>', '"', "'", '&', ';']
        sanitized = user_input

        for char in dangerous_chars:
            sanitized = sanitized.replace(char, '')

        return sanitized.strip()


if __name__ == '__main__':
    # Example usage
    result = calculate_fibonacci(10)
    print(f"10th Fibonacci number: {result}")

    # Validate email
    validator = DataValidator()
    email = "test@example.com"
    is_valid = validator.validate_email(email)
    print(f"{email} is {'valid' if is_valid else 'invalid'}")
