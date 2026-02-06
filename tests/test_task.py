"""Unit tests for Task model."""
import pytest
from models import User, Project, Task


@pytest.fixture(autouse=True)
def clear_data():
    """Clear all data before and after each test."""
    User.clear_all()
    Project.clear_all()
    Task.clear_all()
    yield
    User.clear_all()
    Project.clear_all()
    Task.clear_all()


def test_task_creation():
    """Test creating a new task."""
    task = Task("Write tests")
    assert task.title == "Write tests"
    assert task.status == "pending"
    assert task.id == 1


def test_task_with_assignment():
    """Test creating a task with assignment."""
    user = User("Alice", "alice@example.com")
    project = Project("CLI Tool", owner=user)
    task = Task("Write tests", assigned_to=user, project=project)
    
    assert task.assigned_to == user
    assert task.project == project
    assert len(project.tasks) == 1


def test_task_validation():
    """Test task input validation."""
    with pytest.raises(ValueError):
        Task("")  # Empty title
    
    with pytest.raises(ValueError):
        Task("Test", status="invalid")  # Invalid status


def test_task_property_setters():
    """Test task property setters."""
    task = Task("Write tests")
    
    task.title = "Write unit tests"
    assert task.title == "Write unit tests"
    
    task.status = "in_progress"
    assert task.status == "in_progress"
    
    with pytest.raises(ValueError):
        task.status = "invalid"  # Invalid status


def test_complete_task():
    """Test completing a task."""
    task = Task("Write tests")
    assert task.status == "pending"
    assert task.completed_at is None
    
    task.complete()
    assert task.status == "completed"
    assert task.completed_at is not None


def test_start_task():
    """Test starting a task."""
    task = Task("Write tests")
    task.start()
    assert task.status == "in_progress"


def test_get_task_by_id():
    """Test retrieving a task by ID."""
    task = Task("Write tests")
    found = Task.get_by_id(task.id)
    assert found == task


def test_get_task_by_title():
    """Test retrieving a task by title."""
    task = Task("Write tests")
    found = Task.get_by_title("Write tests")
    assert found == task
    
    found = Task.get_by_title("write tests")  # Case insensitive
    assert found == task


def test_task_to_dict():
    """Test converting task to dictionary."""
    user = User("Alice", "alice@example.com")
    project = Project("CLI Tool")
    task = Task("Write tests", assigned_to=user, project=project)
    
    task_dict = task.to_dict()
    assert task_dict["title"] == "Write tests"
    assert task_dict["status"] == "pending"
    assert task_dict["assigned_to_id"] == user.id
    assert task_dict["project_id"] == project.id


def test_task_from_dict():
    """Test creating task from dictionary."""
    data = {
        "id": 5,
        "title": "Write tests",
        "status": "in_progress"
    }
    
    task = Task.from_dict(data)
    assert task.id == 5
    assert task.title == "Write tests"
    assert task.status == "in_progress"