import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import random

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List")
        self.root.geometry("700x800")
        self.root.configure(bg="#000000")

        self.tasks = []

        self.categories = ["Personal", "Work", "Shopping", "Health", "Other"]
        self.priorities = ["High", "Medium", "Low"]

        header = tk.Frame(root, bg="#1e1e1e", pady=20)
        header.pack(fill="x")

        title = tk.Label(
            header,
            text="✨ To-Do List",
            font=("Helvetica", 28, "bold"),
            bg="#1e1e1e",
            fg="#ffffff"
        )
        title.pack()

        subtitle = tk.Label(
            header,
            text="Organize • Track • Achieve 🌟",
            font=("Helvetica", 14, "italic"),
            bg="#1e1e1e",
            fg="#b0b0b0"
        )
        subtitle.pack(pady=(5, 0))

        input_section = tk.Frame(root, bg="#000000", pady=25, padx=40)
        input_section.pack(fill="x")

        tk.Label(input_section, text="📝 Task:", font=("Helvetica", 12, "bold"), bg="#000000", fg="#e0e0e0").grid(row=0, column=0, sticky="w", pady=(0, 8))
        self.task_entry = tk.Entry(input_section, font=("Helvetica", 14), width=45, relief="solid", bd=1, bg="#2d2d2d", fg="white", insertbackground="white")
        self.task_entry.grid(row=1, column=0, columnspan=3, pady=(0, 15), ipady=8, sticky="ew")

        tk.Label(input_section, text="⭐ Priority:", font=("Helvetica", 12, "bold"), bg="#000000", fg="#e0e0e0").grid(row=2, column=0, sticky="w", pady=(0, 8))
        self.priority_var = tk.StringVar(value="Medium")
        priority_combo = ttk.Combobox(input_section, textvariable=self.priority_var, values=self.priorities, state="readonly", width=20, font=("Helvetica", 12))
        priority_combo.grid(row=3, column=0, pady=(0, 20), sticky="w")

        tk.Label(input_section, text="📌 Category:", font=("Helvetica", 12, "bold"), bg="#000000", fg="#e0e0e0").grid(row=2, column=1, sticky="w", padx=(40, 0), pady=(0, 8))
        self.category_var = tk.StringVar(value="Personal")
        category_combo = ttk.Combobox(input_section, textvariable=self.category_var, values=self.categories, state="readonly", width=20, font=("Helvetica", 12))
        category_combo.grid(row=3, column=1, pady=(0, 20), padx=(40, 0), sticky="w")

        tk.Label(input_section, text="📅 Due Date:", font=("Helvetica", 12, "bold"), bg="#000000", fg="#e0e0e0").grid(row=2, column=2, sticky="w", padx=(40, 0), pady=(0, 8))
        self.due_date_entry = tk.Entry(input_section, font=("Helvetica", 12), width=15, bg="#2d2d2d", fg="#aaaaaa", insertbackground="white")
        self.due_date_entry.insert(0, "YYYY-MM-DD")
        self.due_date_entry.grid(row=3, column=2, pady=(0, 20), padx=(40, 0), sticky="w")

        input_section.grid_columnconfigure(0, weight=1)

        btn_frame = tk.Frame(root, bg="#000000")
        btn_frame.pack(pady=15)

        self.add_btn = tk.Button(
            btn_frame,
            text="+ Add Task",
            command=self.add_task,
            font=("Helvetica", 14, "bold"),
            bg="#00d2ff",      # Bright cyan pastel
            fg="white",
            activebackground="#33dbff",
            relief="flat",
            padx=25,
            pady=12,
            cursor="hand2"
        )
        self.add_btn.grid(row=0, column=0, padx=15)

        self.update_btn = tk.Button(
            btn_frame,
            text="Update Task",
            command=self.update_task,
            font=("Helvetica", 14, "bold"),
            bg="#ff6bcb",      # Soft magenta pastel
            fg="white",
            activebackground="#ff8ee0",
            relief="flat",
            padx=25,
            pady=12,
            cursor="hand2",
            state="disabled"
        )
        self.update_btn.grid(row=0, column=1, padx=15)

        self.delete_btn = tk.Button(
            btn_frame,
            text="Delete Task",
            command=self.delete_selected_task,
            font=("Helvetica", 14, "bold"),
            bg="#d32f2f",
            fg="white",
            activebackground="#f44336",
            relief="flat",
            padx=25,
            pady=12,
            cursor="hand2",
            state="disabled"
        )
        self.delete_btn.grid(row=0, column=2, padx=15)

        canvas = tk.Canvas(root, bg="#000000", highlightthickness=0)
        scrollbar = ttk.Scrollbar(root, orient="vertical", command=canvas.yview)
        self.task_frame = tk.Frame(canvas, bg="#000000")

        self.task_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=self.task_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True, padx=30, pady=(10, 30))
        scrollbar.pack(side="right", fill="y")

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TCombobox", fieldbackground="#2d2d2d", background="#2d2d2d", foreground="white", arrowcolor="white")

        self.selected_index = None
        self.refresh_task_list()

    def add_task(self):
        text = self.task_entry.get().strip()
        if not text:
            messagebox.showwarning("Warning", "Task description cannot be empty!")
            return

        priority = self.priority_var.get()
        category = self.category_var.get()
        due_date = self.due_date_entry.get().strip()
        if due_date == "YYYY-MM-DD":
            due_date = ""

        self.tasks.append({
            "text": text,
            "priority": priority,
            "category": category,
            "due_date": due_date,
            "done": False,
            "created": datetime.now().strftime("%Y-%m-%d %H:%M")
        })

        self.clear_inputs()
        self.refresh_task_list()
        messagebox.showinfo("Success", "Task added successfully!")

    def update_task(self):
        if self.selected_index is None:
            messagebox.showwarning("Select Task", "Please select a task to update.")
            return

        text = self.task_entry.get().strip()
        if not text:
            messagebox.showwarning("Warning", "Task description cannot be empty!")
            return

        priority = self.priority_var.get()
        category = self.category_var.get()
        due_date = self.due_date_entry.get().strip()
        if due_date == "YYYY-MM-DD":
            due_date = ""

        self.tasks[self.selected_index].update({
            "text": text,
            "priority": priority,
            "category": category,
            "due_date": due_date
        })

        self.clear_inputs()
        self.selected_index = None
        self.update_btn.config(state="disabled")
        self.delete_btn.config(state="disabled")
        self.refresh_task_list()
        messagebox.showinfo("Updated", "Task updated successfully!")

    def delete_selected_task(self):
        if self.selected_index is None:
            messagebox.showwarning("Select Task", "Please select a task to delete.")
            return

        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this task?"):
            del self.tasks[self.selected_index]
            self.clear_inputs()
            self.selected_index = None
            self.update_btn.config(state="disabled")
            self.delete_btn.config(state="disabled")
            self.refresh_task_list()

    def select_task(self, index):
        self.selected_index = index
        task = self.tasks[index]

        self.clear_inputs()
        self.task_entry.insert(0, task["text"])
        self.priority_var.set(task["priority"])
        self.category_var.set(task["category"])
        due = task["due_date"] if task["due_date"] else "YYYY-MM-DD"
        self.due_date_entry.insert(0, due)

        self.update_btn.config(state="normal")
        self.delete_btn.config(state="normal")

    def toggle_task(self, index):
        self.tasks[index]["done"] = not self.tasks[index]["done"]
        self.refresh_task_list()

    def clear_inputs(self):
        self.task_entry.delete(0, tk.END)
        self.priority_var.set("Medium")
        self.category_var.set("Personal")
        self.due_date_entry.delete(0, tk.END)
        self.due_date_entry.insert(0, "YYYY-MM-DD")

    def refresh_task_list(self):
        for widget in self.task_frame.winfo_children():
            widget.destroy()

        if not self.tasks:
            tk.Label(
                self.task_frame,
                text="No tasks yet! Add one to get started ✨",
                font=("Helvetica", 14, "italic"),
                bg="#000000",
                fg="#666666"
            ).pack(pady=50)
            return

        for i, task in enumerate(self.tasks):
            card = tk.Frame(self.task_frame, bg="#2d2d2d", relief="solid", bd=1, padx=15, pady=12)
            card.pack(fill="x", pady=10, padx=15)

            tag_frame = tk.Frame(card, bg="#2d2d2d")
            tag_frame.pack(fill="x")

            category_color = {
                "Personal": "#a78bfa",   # Soft violet
                "Work": "#f687b3",      # Pastel pink
                "Shopping": "#89d8d3",  # Mint teal
                "Health": "#ffd93d",    # Soft yellow
                "Other": "#c0eb75"      # Light green
            }.get(task["category"], "#666666")

            category_tag = tk.Label(
                tag_frame,
                text=task["category"],
                font=("Helvetica", 10, "bold"),
                bg=category_color,
                fg="white",
                padx=12,
                pady=5
            )
            category_tag.pack(side="left", padx=(0, 8))

            priority_color = {"High": "#ff6b6b", "Medium": "#feca57", "Low": "#48dbfb"}.get(task["priority"], "#666666")
            priority_tag = tk.Label(
                tag_frame,
                text=task["priority"],
                font=("Helvetica", 10, "bold"),
                bg=priority_color,
                fg="white",
                padx=12,
                pady=5
            )
            priority_tag.pack(side="left", padx=(0, 8))

            if task["due_date"]:
                due_tag = tk.Label(
                    tag_frame,
                    text=f"Due: {task['due_date']}",
                    font=("Helvetica", 10, "bold"),
                    bg="#ffd93d",
                    fg="#333",
                    padx=12,
                    pady=5
                )
                due_tag.pack(side="left", padx=(0, 8))

            text_label = tk.Label(
                card,
                text=task["text"],
                font=("Helvetica", 16, "bold"),
                bg="#2d2d2d",
                fg="white" if not task["done"] else "#888888",
                anchor="w",
                justify="left"
            )
            text_label.pack(anchor="w", pady=(8, 4))
            if task["done"]:
                text_label.config(font=("Helvetica", 16, "overstrike"))

            bottom_frame = tk.Frame(card, bg="#2d2d2d")
            bottom_frame.pack(fill="x", pady=(8, 0))

            tk.Button(
                bottom_frame,
                text="Edit",
                command=lambda idx=i: self.select_task(idx),
                bg="#555555",
                fg="white",
                font=("Helvetica", 10),
                relief="flat",
                padx=12,
                pady=6,
                activebackground="#777777"
            ).pack(side="left")

            done_text = "✔ Mark Done" if not task["done"] else "Undo"
            done_bg = "#00c853" if not task["done"] else "#ff4444"
            tk.Button(
                bottom_frame,
                text=done_text,
                command=lambda idx=i: self.toggle_task(idx),
                bg=done_bg,
                fg="white",
                font=("Helvetica", 10, "bold"),
                relief="flat",
                padx=12,
                pady=6,
                activebackground="#33eb91" if not task["done"] else "#ff7777"
            ).pack(side="right")

            tk.Button(
                bottom_frame,
                text="Delete",
                command=lambda idx=i: self.delete_task(idx),
                bg="#d32f2f",
                fg="white",
                font=("Helvetica", 10),
                relief="flat",
                padx=12,
                pady=6,
                activebackground="#f44336"
            ).pack(side="right", padx=(8, 0))


if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()