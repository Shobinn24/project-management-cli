"""User model for the project management system."""
from typing import List, Optional
from datetime import datetime


class User:
    """Represents a user in the project management system."""
    
    # Class attribute to track all users
    _users = {}
    _next_id = 1
    
    def __init__(self, name: str, email: str):
        """
        Initialize a new user.
        
        Args:
            name: User's full name
            email: User's email address
        
        Raises:
            ValueError: If name or email is empty
        """
        if not name or not name.strip():
            raise ValueError("Name cannot be empty")
        if not email or not email.strip():
            raise ValueError("Email cannot be empty")
        if "@" not in email:
            raise ValueError("Invalid email format")
            
        self._id = User._next_id
        User._next_id += 1
        self._name = name.strip()
        self._email = email.strip()
        self._projects = []
        self._created_at = datetime.now().isoformat()
        
        # Register user
        User._users[self._id] = self
    
    @property
    def id(self) -> int:
        """Get user ID."""
        return self._id
    
    @property
    def name(self) -> str:
        """Get user name."""
        return self._name
    
    @name.setter
    def name(self, value: str):
        """Set user name with validation."""
        if not value or not value.strip():
            raise ValueError("Name cannot be empty")
        self._name = value.strip()
    
    @property
    def email(self) -> str:
        """Get user email."""
        return self._email
    
    @email.setter
    def email(self, value: str):
        """Set user email with validation."""
        if not value or not value.strip():
            raise ValueError("Email cannot be empty")
        if "@" not in value:
            raise ValueError("Invalid email format")
        self._email = value.strip()
    
    @property
    def projects(self) -> List:
        """Get list of user's projects."""
        return self._projects.copy()
    
    @property
    def created_at(self) -> str:
        """Get creation timestamp."""
        return self._created_at
    
    def add_project(self, project) -> None:
        """
        Add a project to the user's project list.
        
        Args:
            project: Project instance to add
        """
        if project not in self._projects:
            self._projects.append(project)
    
    def remove_project(self, project) -> bool:
        """
        Remove a project from the user's project list.
        
        Args:
            project: Project instance to remove
            
        Returns:
            True if removed, False if not found
        """
        if project in self._projects:
            self._projects.remove(project)
            return True
        return False
    
    @classmethod
    def get_by_id(cls, user_id: int) -> Optional['User']:
        """
        Retrieve a user by ID.
        
        Args:
            user_id: The user's ID
            
        Returns:
            User instance or None if not found
        """
        return cls._users.get(user_id)
    
    @classmethod
    def get_by_name(cls, name: str) -> Optional['User']:
        """
        Retrieve a user by name.
        
        Args:
            name: The user's name
            
        Returns:
            User instance or None if not found
        """
        for user in cls._users.values():
            if user.name.lower() == name.lower():
                return user
        return None
    
    @classmethod
    def get_all(cls) -> List['User']:
        """
        Get all users.
        
        Returns:
            List of all User instances
        """
        return list(cls._users.values())
    
    @classmethod
    def clear_all(cls) -> None:
        """Clear all users (for testing)."""
        cls._users.clear()
        cls._next_id = 1
    
    def to_dict(self) -> dict:
        """
        Convert user to dictionary for serialization.
        
        Returns:
            Dictionary representation of the user
        """
        return {
            "id": self._id,
            "name": self._name,
            "email": self._email,
            "created_at": self._created_at,
            "project_ids": [p.id for p in self._projects]
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'User':
        """
        Create a user from dictionary data.
        
        Args:
            data: Dictionary containing user data
            
        Returns:
            User instance
        """
        user = cls.__new__(cls)
        user._id = data["id"]
        user._name = data["name"]
        user._email = data["email"]
        user._created_at = data.get("created_at", datetime.now().isoformat())
        user._projects = []
        
        # Update class tracking
        cls._users[user._id] = user
        if user._id >= cls._next_id:
            cls._next_id = user._id + 1
            
        return user
    
    def __str__(self) -> str:
        """String representation for display."""
        return f"User(id={self._id}, name='{self._name}', email='{self._email}', projects={len(self._projects)})"
    
    def __repr__(self) -> str:
        """Developer representation."""
        return f"User(id={self._id}, name='{self._name}', email='{self._email}')"