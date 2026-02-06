"""Project model for the project management system."""
from typing import List, Optional
from datetime import datetime


class Project:
    """Represents a project in the management system."""
    
    # Class attributes to track all projects
    _projects = {}
    _next_id = 1
    
    def __init__(self, title: str, description: str = "", due_date: Optional[str] = None, owner=None):
        """
        Initialize a new project.
        
        Args:
            title: Project title
            description: Project description (optional)
            due_date: Due date in YYYY-MM-DD format (optional)
            owner: User who owns this project (optional)
            
        Raises:
            ValueError: If title is empty or due_date format is invalid
        """
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")
            
        self._id = Project._next_id
        Project._next_id += 1
        self._title = title.strip()
        self._description = description.strip()
        self._due_date = due_date
        self._owner = owner
        self._tasks = []
        self._contributors = []
        self._created_at = datetime.now().isoformat()
        self._status = "active"  # active, completed, archived
        
        # Register project
        Project._projects[self._id] = self
        
        # Add to owner if provided
        if owner:
            owner.add_project(self)
    
    @property
    def id(self) -> int:
        """Get project ID."""
        return self._id
    
    @property
    def title(self) -> str:
        """Get project title."""
        return self._title
    
    @title.setter
    def title(self, value: str):
        """Set project title with validation."""
        if not value or not value.strip():
            raise ValueError("Title cannot be empty")
        self._title = value.strip()
    
    @property
    def description(self) -> str:
        """Get project description."""
        return self._description
    
    @description.setter
    def description(self, value: str):
        """Set project description."""
        self._description = value.strip()
    
    @property
    def due_date(self) -> Optional[str]:
        """Get project due date."""
        return self._due_date
    
    @due_date.setter
    def due_date(self, value: Optional[str]):
        """Set project due date."""
        self._due_date = value
    
    @property
    def owner(self):
        """Get project owner."""
        return self._owner
    
    @property
    def tasks(self) -> List:
        """Get list of project's tasks."""
        return self._tasks.copy()
    
    @property
    def contributors(self) -> List:
        """Get list of project contributors."""
        return self._contributors.copy()
    
    @property
    def status(self) -> str:
        """Get project status."""
        return self._status
    
    @status.setter
    def status(self, value: str):
        """Set project status."""
        valid_statuses = ["active", "completed", "archived"]
        if value not in valid_statuses:
            raise ValueError(f"Status must be one of: {valid_statuses}")
        self._status = value
    
    def add_task(self, task) -> None:
        """
        Add a task to the project.
        
        Args:
            task: Task instance to add
        """
        if task not in self._tasks:
            self._tasks.append(task)
    
    def remove_task(self, task) -> bool:
        """
        Remove a task from the project.
        
        Args:
            task: Task instance to remove
            
        Returns:
            True if removed, False if not found
        """
        if task in self._tasks:
            self._tasks.remove(task)
            return True
        return False
    
    def add_contributor(self, user) -> None:
        """
        Add a contributor to the project.
        
        Args:
            user: User instance to add as contributor
        """
        if user not in self._contributors:
            self._contributors.append(user)
    
    def get_task_by_title(self, title: str):
        """
        Find a task by its title.
        
        Args:
            title: Task title to search for
            
        Returns:
            Task instance or None if not found
        """
        for task in self._tasks:
            if task.title.lower() == title.lower():
                return task
        return None
    
    def get_completion_percentage(self) -> float:
        """
        Calculate project completion percentage.
        
        Returns:
            Percentage of completed tasks (0-100)
        """
        if not self._tasks:
            return 0.0
        completed = sum(1 for task in self._tasks if task.status == "completed")
        return (completed / len(self._tasks)) * 100
    
    @classmethod
    def get_by_id(cls, project_id: int) -> Optional['Project']:
        """
        Retrieve a project by ID.
        
        Args:
            project_id: The project's ID
            
        Returns:
            Project instance or None if not found
        """
        return cls._projects.get(project_id)
    
    @classmethod
    def get_by_title(cls, title: str) -> Optional['Project']:
        """
        Retrieve a project by title.
        
        Args:
            title: The project's title
            
        Returns:
            Project instance or None if not found
        """
        for project in cls._projects.values():
            if project.title.lower() == title.lower():
                return project
        return None
    
    @classmethod
    def get_all(cls) -> List['Project']:
        """
        Get all projects.
        
        Returns:
            List of all Project instances
        """
        return list(cls._projects.values())
    
    @classmethod
    def clear_all(cls) -> None:
        """Clear all projects (for testing)."""
        cls._projects.clear()
        cls._next_id = 1
    
    def to_dict(self) -> dict:
        """
        Convert project to dictionary for serialization.
        
        Returns:
            Dictionary representation of the project
        """
        return {
            "id": self._id,
            "title": self._title,
            "description": self._description,
            "due_date": self._due_date,
            "owner_id": self._owner.id if self._owner else None,
            "created_at": self._created_at,
            "status": self._status,
            "task_ids": [t.id for t in self._tasks],
            "contributor_ids": [c.id for c in self._contributors]
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'Project':
        """
        Create a project from dictionary data.
        
        Args:
            data: Dictionary containing project data
            
        Returns:
            Project instance
        """
        project = cls.__new__(cls)
        project._id = data["id"]
        project._title = data["title"]
        project._description = data.get("description", "")
        project._due_date = data.get("due_date")
        project._owner = None  # Will be set during linking
        project._created_at = data.get("created_at", datetime.now().isoformat())
        project._status = data.get("status", "active")
        project._tasks = []
        project._contributors = []
        
        # Update class tracking
        cls._projects[project._id] = project
        if project._id >= cls._next_id:
            cls._next_id = project._id + 1
            
        return project
    
    def __str__(self) -> str:
        """String representation for display."""
        owner_name = self._owner.name if self._owner else "No owner"
        return f"Project(id={self._id}, title='{self._title}', owner='{owner_name}', tasks={len(self._tasks)}, status='{self._status}')"
    
    def __repr__(self) -> str:
        """Developer representation."""
        return f"Project(id={self._id}, title='{self._title}')"