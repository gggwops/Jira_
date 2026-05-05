import json
import os
from datetime import datetime


class GymClass:
    """Represents a gym class"""
    
    def __init__(self, name, time, trainer):
        self.name = name
        self.time = time
        self.trainer = trainer
        self.members = []
        self.created_at = datetime.now().isoformat()

    def add_member(self, member_name):
        """Add a member to this class"""
        if member_name not in self.members:
            self.members.append(member_name)
        else:
            raise ValueError(f"{member_name} is already registered")
    
    def remove_member(self, member_name):
        """Remove a member from this class"""
        if member_name in self.members:
            self.members.remove(member_name)
    
    def get_member_count(self):
        """Get total members in class"""
        return len(self.members)
    
    def to_dict(self):
        """Convert to dictionary for JSON serialization"""
        return {
            "name": self.name,
            "time": self.time,
            "trainer": self.trainer,
            "members": self.members,
            "created_at": self.created_at
        }


class ClassManager:
    """Manages all gym classes and member registrations"""
    
    def __init__(self, data_file="data.json"):
        self.classes = []
        self.data_file = data_file
        self.load_data()

    def add_class(self, name, time, trainer):
        """Add a new class"""
        if not name or not time or not trainer:
            raise ValueError("Class name, time, and trainer are required")
        
        new_class = GymClass(name, time, trainer)
        self.classes.append(new_class)
        self.save_data()
        return new_class

    def register_member(self, class_index, member_name):
        """Register a member for a specific class"""
        if class_index < 0 or class_index >= len(self.classes):
            raise IndexError("Invalid class index")
        
        if not member_name:
            raise ValueError("Member name is required")
        
        self.classes[class_index].add_member(member_name)
        self.save_data()

    def save_data(self):
        """Save all classes to JSON file"""
        try:
            data = [c.to_dict() for c in self.classes]
            with open(self.data_file, "w") as f:
                json.dump(data, f, indent=4)
        except Exception as e:
            print(f"Error saving data: {e}")

    def load_data(self):
        """Load classes from JSON file"""
        try:
            if not os.path.exists(self.data_file):
                # Create empty file if it doesn't exist
                self.save_data()
                return
            
            with open(self.data_file, "r") as f:
                data = json.load(f)
                
                # Handle empty file
                if not data:
                    return
                
                for c in data:
                    gym_class = GymClass(c["name"], c["time"], c["trainer"])
                    gym_class.members = c.get("members", [])
                    if "created_at" in c:
                        gym_class.created_at = c["created_at"]
                    self.classes.append(gym_class)
                    
        except json.JSONDecodeError:
            print("Warning: data.json is corrupted, starting fresh")
            self.save_data()
        except Exception as e:
            print(f"Error loading data: {e}")
