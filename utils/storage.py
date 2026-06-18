import os
import json
import logging
from models.user import User
from models.project import Project
from models.task import Task

# Configure development logs
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("debug.log", encoding="utf-8")
    ]
)
logger = logging.getLogger(__name__)

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
USERS_FILE = os.path.join(DATA_DIR, "users.json")
PROJECTS_FILE = os.path.join(DATA_DIR, "projects.json")
TASKS_FILE = os.path.join(DATA_DIR, "tasks.json")

def initialize_data_dir():
    """Ensure the data directory exists."""
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
        logger.info(f"Created data directory at {DATA_DIR}")

def load_data():
    """Load users, projects, and tasks from JSON files."""
    initialize_data_dir()
    logger.info("Initializing registry and loading files from data storage...")
    
    # Clear existing registries to avoid duplicate elements
    User.clear_registry()
    Project.clear_registry()
    Task.clear_registry()

    # Load Users
    if os.path.exists(USERS_FILE):
        try:
            with open(USERS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                for item in data:
                    User.from_dict(item)
            logger.info("Loaded users from JSON successfully.")
        except (json.JSONDecodeError, KeyError, ValueError) as e:
            logger.warning(f"Failed to parse users data: {e}")
            print(f"Warning: Failed to parse users data. Starting fresh. Error: {e}")

    # Load Projects
    if os.path.exists(PROJECTS_FILE):
        try:
            with open(PROJECTS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                for item in data:
                    Project.from_dict(item)
            logger.info("Loaded projects from JSON successfully.")
        except (json.JSONDecodeError, KeyError, ValueError) as e:
            logger.warning(f"Failed to parse projects data: {e}")
            print(f"Warning: Failed to parse projects data. Starting fresh. Error: {e}")

    # Load Tasks
    if os.path.exists(TASKS_FILE):
        try:
            with open(TASKS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                for item in data:
                    Task.from_dict(item)
            logger.info("Loaded tasks from JSON successfully.")
        except (json.JSONDecodeError, KeyError, ValueError) as e:
            logger.warning(f"Failed to parse tasks data: {e}")
            print(f"Warning: Failed to parse tasks data. Starting fresh. Error: {e}")

def save_data():
    """Save users, projects, and tasks to JSON files."""
    initialize_data_dir()
    logger.info("Saving application registries to data storage...")

    # Save Users
    try:
        users_data = [u.to_dict() for u in User.get_all()]
        with open(USERS_FILE, "w", encoding="utf-8") as f:
            json.dump(users_data, f, indent=4)
        logger.info(f"Saved {len(users_data)} users to JSON.")
    except IOError as e:
        logger.error(f"Error saving users data: {e}")
        print(f"Error saving users data: {e}")

    # Save Projects
    try:
        projects_data = [p.to_dict() for p in Project.get_all()]
        with open(PROJECTS_FILE, "w", encoding="utf-8") as f:
            json.dump(projects_data, f, indent=4)
        logger.info(f"Saved {len(projects_data)} projects to JSON.")
    except IOError as e:
        logger.error(f"Error saving projects data: {e}")
        print(f"Error saving projects data: {e}")

    # Save Tasks
    try:
        tasks_data = [t.to_dict() for t in Task.get_all()]
        with open(TASKS_FILE, "w", encoding="utf-8") as f:
            json.dump(tasks_data, f, indent=4)
        logger.info(f"Saved {len(tasks_data)} tasks to JSON.")
    except IOError as e:
        logger.error(f"Error saving tasks data: {e}")
        print(f"Error saving tasks data: {e}")
