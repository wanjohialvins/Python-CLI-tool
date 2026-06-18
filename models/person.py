class Person:
    """Base class for representation of people in the system."""

    def __init__(self, name, email=""):
        self.name = name
        self.email = email

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value or not isinstance(value, str) or not value.strip():
            raise ValueError("Name must be a non-empty string.")
        self._name = value.strip()

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        # Allow blank email, but validate format if provided
        if value:
            if not isinstance(value, str) or "@" not in value or "." not in value:
                raise ValueError("Invalid email format.")
            self._email = value.strip()
        else:
            self._email = ""

    def __str__(self):
        """Clean string representation of a Person."""
        return f"{self.name} (<{self.email}>)" if self.email else self.name
