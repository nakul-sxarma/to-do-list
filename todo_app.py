"""
Simple To-Do List Application using tkinter
A beginner-friendly app to add, complete, and view tasks
"""

import tkinter as tk
from tkinter import messagebox, ttk


class Task:
    """Simple class to represent a task with description and completion status"""

    def __init__(self, description):
        self.description = description
        self.completed = False

    def mark_completed(self):
        """Mark the task as completed"""
        self.completed = True

    def mark_incomplete(self):
        """Mark the task as incomplete"""
        self.completed = False


class TodoApp:
    """Main To-Do List Application class"""

    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List Application")
        self.root.geometry("500x600")
        self.root.resizable(True, True)


        self.tasks = []


        self.setup_ui()

    def setup_ui(self):
        """Create and arrange all UI elements"""


        title_label = tk.Label(
            self.root,
            text="My To-Do List",
            font=("Arial", 16, "bold"),
            pady=10
        )
        title_label.pack()


        add_frame = tk.Frame(self.root)
        add_frame.pack(pady=10, padx=20, fill="x")


        self.task_entry = tk.Entry(
            add_frame,
            font=("Arial", 12),
            width=30
        )
        self.task_entry.pack(side="left", padx=(0, 10), fill="x", expand=True)


        add_button = tk.Button(
            add_frame,
            text="Add Task",
            command=self.add_task,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 10, "bold"),
            pady=5
        )
        add_button.pack(side="right")


        self.task_entry.bind("<Return>", lambda event: self.add_task())


        list_frame = tk.Frame(self.root)
        list_frame.pack(pady=20, padx=20, fill="both", expand=True)


        list_label = tk.Label(
            list_frame,
            text="Tasks:",
            font=("Arial", 12, "bold")
        )
        list_label.pack(anchor="w")


        self.setup_scrollable_task_list(list_frame)


        buttons_frame = tk.Frame(self.root)
        buttons_frame.pack(pady=10)


        clear_button = tk.Button(
            buttons_frame,
            text="Clear Completed",
            command=self.clear_completed_tasks,
            bg="#ff6b6b",
            fg="white",
            font=("Arial", 10),
            padx=15
        )
        clear_button.pack(side="left", padx=5)


        refresh_button = tk.Button(
            buttons_frame,
            text="Refresh View",
            command=self.refresh_task_display,
            bg="#3498db",
            fg="white",
            font=("Arial", 10),
            padx=15
        )
        refresh_button.pack(side="left", padx=5)

    def setup_scrollable_task_list(self, parent):
        """Create a scrollable area for the task list"""


        canvas = tk.Canvas(parent, bg="white", highlightthickness=1)
        scrollbar = ttk.Scrollbar(parent, orient="vertical", command=canvas.yview)


        self.tasks_frame = tk.Frame(canvas, bg="white")


        canvas.configure(yscrollcommand=scrollbar.set)
        canvas_frame = canvas.create_window((0, 0), window=self.tasks_frame, anchor="nw")


        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")


        def configure_scroll_region(event):
            canvas.configure(scrollregion=canvas.bbox("all"))

        def configure_canvas_width(event):
            canvas.itemconfig(canvas_frame, width=canvas.winfo_width())

        self.tasks_frame.bind("<Configure>", configure_scroll_region)
        canvas.bind("<Configure>", configure_canvas_width)


        self.canvas = canvas

    def add_task(self):
        """Add a new task to the list"""


        task_text = self.task_entry.get().strip()


        if not task_text:
            messagebox.showwarning("Warning", "Please enter a task description!")
            return


        new_task = Task(task_text)
        self.tasks.append(new_task)


        self.task_entry.delete(0, tk.END)


        self.refresh_task_display()


        print(f"Added task: {task_text}")

    def toggle_task_completion(self, task_index):
        """Toggle completion status of a task"""

        if 0 <= task_index < len(self.tasks):
            task = self.tasks[task_index]
            if task.completed:
                task.mark_incomplete()
            else:
                task.mark_completed()

            # Refresh display to show changes
            self.refresh_task_display()

    def delete_task(self, task_index):
        """Delete a task from the list"""

        if 0 <= task_index < len(self.tasks):
            deleted_task = self.tasks.pop(task_index)
            print(f"Deleted task: {deleted_task.description}")

            # Refresh display
            self.refresh_task_display()

    def clear_completed_tasks(self):
        """Remove all completed tasks from the list"""

        initial_count = len(self.tasks)
        self.tasks = [task for task in self.tasks if not task.completed]
        removed_count = initial_count - len(self.tasks)

        if removed_count > 0:
            print(f"Removed {removed_count} completed task(s)")
            self.refresh_task_display()
        else:
            messagebox.showinfo("Info", "No completed tasks to clear!")

    def refresh_task_display(self):
        """Update the task list display"""

        # Clear existing task widgets
        for widget in self.tasks_frame.winfo_children():
            widget.destroy()

        # If no tasks, show message
        if not self.tasks:
            no_tasks_label = tk.Label(
                self.tasks_frame,
                text="No tasks yet! Add one above.",
                font=("Arial", 11),
                fg="gray",
                bg="white"
            )
            no_tasks_label.pack(pady=20)
            return

        # Create widget for each task
        for index, task in enumerate(self.tasks):
            self.create_task_widget(index, task)

        # Update canvas scroll region
        self.tasks_frame.update_idletasks()
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def create_task_widget(self, index, task):
        """Create a widget to display a single task"""

        # Frame for this task
        task_frame = tk.Frame(
            self.tasks_frame,
            bg="white",
            relief="solid",
            bd=1,
            pady=5,
            padx=5
        )
        task_frame.pack(fill="x", padx=5, pady=2)

        # Checkbox/button to toggle completion
        checkbox_text = "✓" if task.completed else "☐"
        checkbox_color = "#4CAF50" if task.completed else "#666"

        checkbox_button = tk.Button(
            task_frame,
            text=checkbox_text,
            command=lambda: self.toggle_task_completion(index),
            width=3,
            fg=checkbox_color,
            font=("Arial", 12, "bold"),
            relief="flat",
            bg="white"
        )
        checkbox_button.pack(side="left", padx=(0, 10))

        # Task description label
        description_style = {}
        if task.completed:
            description_style = {
                "fg": "gray",
                "font": ("Arial", 11, "overstrike")
            }
        else:
            description_style = {
                "fg": "black",
                "font": ("Arial", 11)
            }

        description_label = tk.Label(
            task_frame,
            text=task.description,
            bg="white",
            anchor="w",
            **description_style
        )
        description_label.pack(side="left", fill="x", expand=True)

        # Delete button
        delete_button = tk.Button(
            task_frame,
            text="✕",
            command=lambda: self.delete_task(index),
            width=3,
            fg="#ff6b6b",
            font=("Arial", 10, "bold"),
            relief="flat",
            bg="white"
        )
        delete_button.pack(side="right")


def main():
    """Main function to run the application"""

    # Create main window
    root = tk.Tk()

    # Create and run the app
    app = TodoApp(root)

    # Start the GUI event loop
    root.mainloop()


if __name__ == "__main__":
    main()
