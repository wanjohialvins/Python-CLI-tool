class Task:
    """Represents a task within a project, optionally assigned to a user."""

    _id_counter = 0
    _registry = []

    def __init__(self, project_id, title, status="Pending", assigned_to=None, id=None):
        self.project_id = int(project_id)
        self.title = title
        self.status = status
        self.assigned_to = int(assigned_to) if assigned_to is not None else None

        if id is None:
            Task._id_counter += 1
            self._id = Task._id_counter
        else:
            self._id = int(id)
            if self._id > Task._id_counter:
                Task._id_counter = self._id

        if self not in Task._registry:
            Task._registry.append(self)

    @property
    def id(self):
        return self._id

    @property
    def title(self):
        return self._title

    @title.setter
    def title(self, value):
        if not value or not isinstance(value, str) or not value.strip():
            raise ValueError("Task title must be a non-empty string.")
        self._title = value.strip()

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        valid_statuses = ["Pending", "Complete"]
        if value not in valid_statuses:
            raise ValueError(f"Status must be one of {valid_statuses}")
        self._status = value

    def to_dict(self):
        """Convert the Task instance into a dictionary."""
        return {
            "id": self.id,
            "project_id": self.project_id,
            "title": self.title,
            "status": self.status,
            "assigned_to": self.assigned_to
        }

    def __str__(self):
        """Clean string representation of a Task."""
        return f"Task #{self.id}: '{self.title}' [{self.status}]"

    @classmethod
    def from_dict(cls, data):
        """Create a Task instance from dictionary data."""
        return cls(
            project_id=data["project_id"],
            title=data["title"],
            status=data.get("status", "Pending"),
            assigned_to=data.get("assigned_to"),
            id=data["id"]
        )

    @classmethod
    def get_all(cls):
        """Retrieve the list of all Task objects."""
        return cls._registry

    @classmethod
    def find_by_id(cls, task_id):
        """Find a task by its ID."""
        for t in cls._registry:
            if t.id == int(task_id):
                return t
        return None

    @classmethod
    def find_by_project(cls, project_id):
        """Find all tasks belonging to a project ID."""
        target_pid = int(project_id)
        return [t for t in cls._registry if t.project_id == target_pid]

    @classmethod
    def find_by_assigned_user(cls, user_id):
        """Find all tasks assigned to a user ID."""
        target_uid = int(user_id)
        return [t for t in cls._registry if t.assigned_to == target_uid]

    @classmethod
    def clear_registry(cls):
        """Clear all registered tasks (mainly for testing)."""
        cls._registry.clear()
        cls._id_counter = 0
