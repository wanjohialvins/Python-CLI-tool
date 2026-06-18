from models.person import Person

class User(Person):
    """Represents a user in the project management tool."""

    _id_counter = 0
    _registry = []

    def __init__(self, name, email="", id=None):
        super().__init__(name, email)
        if id is None:
            User._id_counter += 1
            self._id = User._id_counter
        else:
            self._id = int(id)
            if self._id > User._id_counter:
                User._id_counter = self._id
        
        # Add to registry if not already present
        if self not in User._registry:
            User._registry.append(self)

    @property
    def id(self):
        return self._id

    def to_dict(self):
        """Convert the User instance into a dictionary."""
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email
        }

    def __str__(self):
        """Clean string representation of a User."""
        return f"User #{self.id}: {super().__str__()}"

    @classmethod
    def from_dict(cls, data):
        """Create a User instance from dictionary data."""
        return cls(name=data["name"], email=data.get("email", ""), id=data["id"])

    @classmethod
    def get_all(cls):
        """Retrieve the list of all User objects."""
        return cls._registry

    @classmethod
    def find_by_id(cls, user_id):
        """Find a user by their ID."""
        for u in cls._registry:
            if u.id == int(user_id):
                return u
        return None

    @classmethod
    def find_by_name(cls, name):
        """Find a user by their name (case-insensitive search)."""
        search_name = name.strip().lower()
        for u in cls._registry:
            if u.name.lower() == search_name:
                return u
        return None

    @classmethod
    def clear_registry(cls):
        """Clear all registered users (mainly for testing)."""
        cls._registry.clear()
        cls._id_counter = 0
