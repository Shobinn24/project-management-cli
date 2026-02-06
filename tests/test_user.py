"""Unit tests for User model."""
import pytest
from models import User, Project


@pytest.fixture(autouse=True)
def clear_users():
    """Clear all users before and after each test."""
    User.clear_all()
    Project.clear_all()
    yield
    User.clear_all()
    Project.clear_all()


def test_user_creation():
    """Test creating a new user."""
    user = User("Alice", "alice@example.com")
    assert user.name == "Alice"
    assert user.email == "alice@example.com"
    assert user.id == 1
    assert len(user.projects) == 0


def test_user_validation():
    """Test user input validation."""
    with pytest.raises(ValueError):
        User("", "alice@example.com")  # Empty name
    
    with pytest.raises(ValueError):
        User("Alice", "")  # Empty email
    
    with pytest.raises(ValueError):
        User("Alice", "invalid-email")  # Invalid email format


def test_user_property_setters():
    """Test user property setters with validation."""
    user = User("Alice", "alice@example.com")
    
    user.name = "Alice Smith"
    assert user.name == "Alice Smith"
    
    user.email = "alice.smith@example.com"
    assert user.email == "alice.smith@example.com"
    
    with pytest.raises(ValueError):
        user.name = ""  # Empty name not allowed


def test_add_project_to_user():
    """Test adding a project to a user."""
    user = User("Alice", "alice@example.com")
    project = Project("CLI Tool", owner=user)
    
    assert len(user.projects) == 1
    assert user.projects[0] == project


def test_remove_project_from_user():
    """Test removing a project from a user."""
    user = User("Alice", "alice@example.com")
    project = Project("CLI Tool", owner=user)
    
    result = user.remove_project(project)
    assert result is True
    assert len(user.projects) == 0
    
    result = user.remove_project(project)
    assert result is False  # Already removed


def test_get_user_by_id():
    """Test retrieving a user by ID."""
    user = User("Alice", "alice@example.com")
    found = User.get_by_id(user.id)
    assert found == user
    assert User.get_by_id(999) is None


def test_get_user_by_name():
    """Test retrieving a user by name."""
    user = User("Alice", "alice@example.com")
    found = User.get_by_name("Alice")
    assert found == user
    
    found = User.get_by_name("alice")  # Case insensitive
    assert found == user
    
    assert User.get_by_name("Bob") is None


def test_get_all_users():
    """Test retrieving all users."""
    user1 = User("Alice", "alice@example.com")
    user2 = User("Bob", "bob@example.com")
    
    all_users = User.get_all()
    assert len(all_users) == 2
    assert user1 in all_users
    assert user2 in all_users


def test_user_to_dict():
    """Test converting user to dictionary."""
    user = User("Alice", "alice@example.com")
    project = Project("CLI Tool", owner=user)
    
    user_dict = user.to_dict()
    assert user_dict["name"] == "Alice"
    assert user_dict["email"] == "alice@example.com"
    assert len(user_dict["project_ids"]) == 1


def test_user_from_dict():
    """Test creating user from dictionary."""
    data = {
        "id": 5,
        "name": "Alice",
        "email": "alice@example.com",
        "created_at": "2024-01-01T12:00:00"
    }
    
    user = User.from_dict(data)
    assert user.id == 5
    assert user.name == "Alice"
    assert user.email == "alice@example.com"


def test_user_str_repr():
    """Test user string representations."""
    user = User("Alice", "alice@example.com")
    
    str_repr = str(user)
    assert "Alice" in str_repr
    assert "alice@example.com" in str_repr
    
    repr_str = repr(user)
    assert "User" in repr_str