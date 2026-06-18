class Project:
    """Represents a project assigned to a user."""

    _id_counter = 0
    _registry = []

    def __init__(self, user_id, title, description="", due_date="", id=None):
        self.user_id = int(user_id)
        self.title = title
        self.description = description
        self.due_date = due_date

        if id is None:
            Project._id_counter += 1
            self._id = Project._id_counter
        else:
            self._id = int(id)
            if self._id > Project._id_counter:
                Project._id_counter = self._id

        if self not in Project._registry:
            Project._registry.append(self)

    @property
    def id(self):
        return self._id

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not value or not isinstance(value, str) or not value.strip():
            raise ValueError("Project title must be a non-empty string.")
        self._title = value.strip()

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        self._description = str(value).strip() if value else ""

    @property
    def due_date(self):
        return self._due_date

    @due_date.setter
    def due_date(self, value):
        self._due_date = str(value).strip() if value else ""

    def to_dict(self):
        """Convert the Project instance into a dictionary."""
        return {
            "id": self.id,
            "user_id": self.user_id,
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date
        }

    def __str__(self):
        """Clean string representation of a Project."""
        return f"Project #{self.id}: '{self.title}'"

    @classmethod
    def from_dict(cls, data):
        """Create a Project instance from dictionary data."""
        return cls(
            user_id=data["user_id"],
            title=data["title"],
            description=data.get("description", ""),
            due_date=data.get("due_date", ""),
            id=data["id"]
        )

    @classmethod
    def get_all(cls):
        """Retrieve the list of all Project objects."""
        return cls._registry

    @classmethod
    def find_by_id(cls, project_id):
        """Find a project by its ID."""
        for p in cls._registry:
            if p.id == int(project_id):
                return p
        return None

    @classmethod
    def find_by_title(cls, title):
        """Find a project by its title (case-insensitive search)."""
        search_title = title.strip().lower()
        for p in cls._registry:
            if p.title.lower() == search_title:
                return p
        return None

    @classmethod
    def find_by_user(cls, user_id):
        """Find all projects belonging to a user ID."""
        target_uid = int(user_id)
        return [p for p in cls._registry if p.user_id == target_uid]

    @classmethod
    def clear_registry(cls):
        """Clear all registered projects (mainly for testing)."""
        cls._registry.clear()
        cls._id_counter = 0
