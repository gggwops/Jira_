import tkinter as tk
from tkinter import messagebox, simpledialog
from classes import ClassManager

manager = ClassManager()

def add_class():
    """Add a new gym class"""
    name = name_entry.get()
    time = time_entry.get()
    trainer = trainer_entry.get()
    
    # Validation: prevent empty inputs
    if not name or not time or not trainer:
        messagebox.showerror("Error", "Please fill in all fields!")
        return
    
    try:
        manager.add_class(name, time, trainer)
        update_list()
        messagebox.showinfo("Success", f"Class '{name}' added successfully!")
        
        # Clear input fields
        name_entry.delete(0, tk.END)
        time_entry.delete(0, tk.END)
        trainer_entry.delete(0, tk.END)
    except Exception as e:
        messagebox.showerror("Error", f"Failed to add class: {str(e)}")

def delete_class():
    """Delete selected class"""
    selected = class_listbox.curselection()
    if not selected:
        messagebox.showerror("Error", "Please select a class to delete!")
        return
    
    if messagebox.askyesno("Confirm", "Are you sure you want to delete this class?"):
        manager.classes.pop(selected[0])
        manager.save_data()
        update_list()
        messagebox.showinfo("Success", "Class deleted!")

def register_member():
    """Register a member for selected class"""
    selected = class_listbox.curselection()
    if not selected:
        messagebox.showerror("Error", "Please select a class first!")
        return
    
    member = member_entry.get()
    if not member:
        messagebox.showerror("Error", "Please enter a member name!")
        return
    
    try:
        manager.register_member(selected[0], member)
        update_list()
        messagebox.showinfo("Success", f"Member '{member}' registered!")
        member_entry.delete(0, tk.END)
    except Exception as e:
        messagebox.showerror("Error", f"Failed to register member: {str(e)}")

def view_members():
    """View all members in selected class"""
    selected = class_listbox.curselection()
    if not selected:
        messagebox.showerror("Error", "Please select a class!")
        return
    
    class_obj = manager.classes[selected[0]]
    if not class_obj.members:
        messagebox.showinfo("Members", f"No members registered for '{class_obj.name}'")
    else:
        members_list = "\n".join(class_obj.members)
        messagebox.showinfo(
            f"Members in {class_obj.name}",
            f"Total: {len(class_obj.members)}\n\n{members_list}"
        )

def update_list():
    """Refresh the class list display"""
    class_listbox.delete(0, tk.END)
    for i, c in enumerate(manager.classes):
        display_text = f"{c.name} - {c.time} - Trainer: {c.trainer} ({len(c.members)} members)"
        class_listbox.insert(tk.END, display_text)

def run_app():
    """Main GUI application"""
    global root, name_entry, time_entry, trainer_entry, member_entry, class_listbox
    
    # Window
    root = tk.Tk()
    root.title("🏋️ Gym Management System - Sprint 3: Class Scheduling")
    root.geometry("700x600")
    
    # === ADD CLASS SECTION ===
    tk.Label(root, text="📝 ADD NEW CLASS", font=("Arial", 12, "bold")).pack(pady=10)
    
    tk.Label(root, text="Class Name:").pack()
    name_entry = tk.Entry(root, width=50)
    name_entry.pack(pady=5)
    
    tk.Label(root, text="Time (e.g., Monday 9:00 AM):").pack()
    time_entry = tk.Entry(root, width=50)
    time_entry.pack(pady=5)
    
    tk.Label(root, text="Trainer Name:").pack()
    trainer_entry = tk.Entry(root, width=50)
    trainer_entry.pack(pady=5)
    
    tk.Button(root, text="✅ Add Class", command=add_class, bg="#4CAF50", fg="white", width=50).pack(pady=10)
    
    # === CLASSES LIST SECTION ===
    tk.Label(root, text="📚 AVAILABLE CLASSES", font=("Arial", 12, "bold")).pack(pady=10)
    
    class_listbox = tk.Listbox(root, width=80, height=8)
    class_listbox.pack(pady=5)
    
    # Scrollbar for listbox
    scrollbar = tk.Scrollbar(root)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    class_listbox.config(yscrollcommand=scrollbar.set)
    scrollbar.config(command=class_listbox.yview)
    
    # Class management buttons
    button_frame = tk.Frame(root)
    button_frame.pack(pady=5)
    tk.Button(button_frame, text="👥 View Members", command=view_members, bg="#2196F3", fg="white").pack(side=tk.LEFT, padx=5)
    tk.Button(button_frame, text="🗑️  Delete Class", command=delete_class, bg="#f44336", fg="white").pack(side=tk.LEFT, padx=5)
    
    # === REGISTER MEMBER SECTION ===
    tk.Label(root, text="👤 REGISTER MEMBER FOR CLASS", font=("Arial", 12, "bold")).pack(pady=10)
    
    tk.Label(root, text="Member Name:").pack()
    member_entry = tk.Entry(root, width=50)
    member_entry.pack(pady=5)
    
    tk.Button(root, text="✅ Register Member", command=register_member, bg="#FF9800", fg="white", width=50).pack(pady=10)
    
    # Load and display classes
    update_list()
    
    # Start the GUI
    root.mainloop()

if __name__ == "__main__":
    run_app()