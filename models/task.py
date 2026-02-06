"""Task model for the project management system."""
from typing import Optional
from datetime import datetime


class Task:
    """Represents a task in a project."""
    
    # Class attributes to track all tasks
    _tasks = {}
    _next_id = 1
    
    def __init__(self, title: str, status: str = "pending", assigned_to=None, project=None):
        """
        Initialize a new task.
        
        Args:
            title: Task title
            status: Task status (pending, in_progress, completed)
            assigned_to: User assigned to this task (optional)
            project: Project this task belongs to (optional)
            
        Raises:
            ValueError: If title is empty or status is invalid
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")
            
        valid_statuses = ["pending", "in_progress", "completed"]
        if status not in valid_statuses:
            raise ValueError(f"Status must be one of: {valid_statuses}")
            
        self._id = Task._next_id
        Task._next_id += 1
        self._title = title.strip()
        self._status = status
        self._assigned_to = assigned_to
        self._project = project
        self._created_at = datetime.now().isoformat()
        self._completed_at = None
        
        # Register task
        Task._tasks[self._id] = self
        
        # Add to project if provided
        if project:
            project.add_task(self)
    
    @property
    def id(self) -> int:
        """Get task ID."""
        return self._id
    
    @property
    def title(self) -> str:
        """Get task title."""
        return self._title
    
    @title.setter
    def title(self, value: str):
        """Set task title with validation."""
        if not value or not value.strip():
            raise ValueError("Title cannot be empty")
        self._title = value.strip()
    
    @property
    def status(self) -> str:
        """Get task status."""
        return self._status
    
    @status.setter
    def status(self, value: str):
        """Set task status with validation."""
        valid_statuses = ["pending", "in_progress", "completed"]
        if value not in valid_statuses:
            raise ValueError(f"Status must be one of: {valid_statuses}")
        self._status = value
        
        # Track completion time
        if value == "completed" and not self._completed_at:
            self._completed_at = datetime.now().isoformat()
    
    @property
    def assigned_to(self):
        """Get assigned user."""
        return self._assigned_to
    
    @assigned_to.setter
    def assigned_to(self, user):
        """Set assigned user."""
        self._assigned_to = user
    
    @property
    def project(self):
        """Get associated project."""
        return self._project
    
    @property
    def created_at(self) -> str:
        """Get creation timestamp."""
        return self._created_at
    
    @property
    def completed_at(self) -> Optional[str]:
        """Get completion timestamp."""
        return self._completed_at
    
    def complete(self) -> None:
        """Mark task as completed."""
        self.status = "completed"
        print(f"✅ Task '{self._title}' marked as completed.")
    
    def start(self) -> None:
        """Mark task as in progress."""
        self.status = "in_progress"
        print(f"🚀 Task '{self._title}' is now in progress.")
    
    @classmethod
    def get_by_id(cls, task_id: int) -> Optional['Task']:
        """
        Retrieve a task by ID.
        
        Args:
            task_id: The task's ID
            
        Returns:
            Task instance or None if not found
        """
        return cls._tasks.get(task_id)
    
    @classmethod
    def get_by_title(cls, title: str) -> Optional['Task']:
        """
        Retrieve a task by title.
        
        Args:
            title: The task's title
            
        Returns:
            Task instance or None if not found
        """
        for task in cls._tasks.values():
            if task.title.lower() == title.lower():
                return task
        return None
    
    @classmethod
    def get_all(cls) -> list:
        """
        Get all tasks.
        
        Returns:
            List of all Task instances
        """
        return list(cls._tasks.values())
    
    @classmethod
    def clear_all(cls) -> None:
        """Clear all tasks (for testing)."""
        cls._tasks.clear()
        cls._next_id = 1
    
    def to_dict(self) -> dict:
        """
        Convert task to dictionary for serialization.
        
        Returns:
            Dictionary representation of the task
        """
        return {
            "id": self._id,
            "title": self._title,
            "status": self._status,
            "assigned_to_id": self._assigned_to.id if self._assigned_to else None,
            "project_id": self._project.id if self._project else None,
            "created_at": self._created_at,
            "completed_at": self._completed_at
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Task':
        """
        Create a task from dictionary data.
        
        Args:
            data: Dictionary containing task data
            
        Returns:
            Task instance
        """
        task = cls.__new__(cls)
        task._id = data["id"]
        task._title = data["title"]
        task._status = data.get("status", "pending")
        task._assigned_to = None  # Will be set during linking
        task._project = None  # Will be set during linking
        task._created_at = data.get("created_at", datetime.now().isoformat())
        task._completed_at = data.get("completed_at")
        
        # Update class tracking
        cls._tasks[task._id] = task
        if task._id >= cls._next_id:
            cls._next_id = task._id + 1
            
        return task
    
    def __str__(self) -> str:
        """String representation for display."""
        assignee = self._assigned_to.name if self._assigned_to else "Unassigned"
        return f"Task(id={self._id}, title='{self._title}', status='{self._status}', assigned_to='{assignee}')"
    
    def __repr__(self) -> str:
        """Developer representation."""
        return f"Task(id={self._id}, title='{self._title}', status='{self._status}')"