"""File I/O utilities for persisting data."""
import json
import os
from typing import Dict, Any
from models import User, Project, Task


class FileManager:
    """Manages loading and saving data to JSON files."""
    
    DATA_DIR = "data"
    USERS_FILE = os.path.join(DATA_DIR, "users.json")
    PROJECTS_FILE = os.path.join(DATA_DIR, "projects.json")
    TASKS_FILE = os.path.join(DATA_DIR, "tasks.json")
    
    @classmethod
    def ensure_data_directory(cls) -> None:
        """Create data directory if it doesn't exist."""
        if not os.path.exists(cls.DATA_DIR):
            os.makedirs(cls.DATA_DIR)
            print(f"📁 Created data directory: {cls.DATA_DIR}")
    
    @classmethod
    def save_all(cls) -> None:
        """Save all users, projects, and tasks to JSON files."""
        cls.ensure_data_directory()
        
        try:
            # Save users
            users_data = [user.to_dict() for user in User.get_all()]
            with open(cls.USERS_FILE, 'w') as f:
                json.dump(users_data, f, indent=2)
            
            # Save projects
            projects_data = [project.to_dict() for project in Project.get_all()]
            with open(cls.PROJECTS_FILE, 'w') as f:
                json.dump(projects_data, f, indent=2)
            
            # Save tasks
            tasks_data = [task.to_dict() for task in Task.get_all()]
            with open(cls.TASKS_FILE, 'w') as f:
                json.dump(tasks_data, f, indent=2)
            
            print("💾 Data saved successfully!")
            
        except IOError as e:
            print(f"❌ Error saving data: {e}")
        except Exception as e:
            print(f"❌ Unexpected error while saving: {e}")
    
    @classmethod
    def load_all(cls) -> None:
        """Load all users, projects, and tasks from JSON files."""
        cls.ensure_data_directory()
        
        # Clear existing data
        User.clear_all()
        Project.clear_all()
        Task.clear_all()
        
        try:
            # Load users
            if os.path.exists(cls.USERS_FILE):
                with open(cls.USERS_FILE, 'r') as f:
                    users_data = json.load(f)
                    for user_dict in users_data:
                        User.from_dict(user_dict)
            
            # Load projects
            if os.path.exists(cls.PROJECTS_FILE):
                with open(cls.PROJECTS_FILE, 'r') as f:
                    projects_data = json.load(f)
                    for project_dict in projects_data:
                        Project.from_dict(project_dict)
            
            # Load tasks
            if os.path.exists(cls.TASKS_FILE):
                with open(cls.TASKS_FILE, 'r') as f:
                    tasks_data = json.load(f)
                    for task_dict in tasks_data:
                        Task.from_dict(task_dict)
            
            # Link relationships
            cls._link_relationships()
            
            print(f"📂 Loaded {len(User.get_all())} users, {len(Project.get_all())} projects, {len(Task.get_all())} tasks")
            
        except json.JSONDecodeError as e:
            print(f"❌ Error parsing JSON: {e}")
        except IOError as e:
            print(f"❌ Error reading files: {e}")
        except Exception as e:
            print(f"❌ Unexpected error while loading: {e}")
    
    @classmethod
    def _link_relationships(cls) -> None:
        """Re-establish object relationships after loading from JSON."""
        # Link projects to users
        for project in Project.get_all():
            project_dict = None
            with open(cls.PROJECTS_FILE, 'r') as f:
                projects_data = json.load(f)
                for pd in projects_data:
                    if pd["id"] == project.id:
                        project_dict = pd
                        break
            
            if project_dict:
                # Link owner
                owner_id = project_dict.get("owner_id")
                if owner_id:
                    owner = User.get_by_id(owner_id)
                    if owner:
                        project._owner = owner
                        owner.add_project(project)
                
                # Link contributors
                for contributor_id in project_dict.get("contributor_ids", []):
                    contributor = User.get_by_id(contributor_id)
                    if contributor:
                        project.add_contributor(contributor)
        
        # Link tasks to projects and users
        for task in Task.get_all():
            task_dict = None
            with open(cls.TASKS_FILE, 'r') as f:
                tasks_data = json.load(f)
                for td in tasks_data:
                    if td["id"] == task.id:
                        task_dict = td
                        break
            
            if task_dict:
                # Link project
                project_id = task_dict.get("project_id")
                if project_id:
                    project = Project.get_by_id(project_id)
                    if project:
                        task._project = project
                        project.add_task(task)
                
                # Link assigned user
                assigned_to_id = task_dict.get("assigned_to_id")
                if assigned_to_id:
                    user = User.get_by_id(assigned_to_id)
                    if user:
                        task._assigned_to = user
    
    @classmethod
    def reset_all(cls) -> None:
        """Delete all data files and clear memory."""
        User.clear_all()
        Project.clear_all()
        Task.clear_all()
        
        for file_path in [cls.USERS_FILE, cls.PROJECTS_FILE, cls.TASKS_FILE]:
            if os.path.exists(file_path):
                os.remove(file_path)
                print(f"🗑️  Deleted {file_path}")
        
        print("🔄 All data has been reset!")