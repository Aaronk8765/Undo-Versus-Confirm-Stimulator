import tkinter as tk
from tkinter import ttk, messagebox

class UndoConfirmSimulator:
    def __init__(self, root):
        self.root = root
        root.title("Undo Versus Confirm Simulator")
        root.geometry("700x500")
        self.original_items = ["Project notes", "Meeting summary", "Draft report", "Reference images", "Task checklist"]
        self.items = self.original_items.copy()
        self.deleted_item = None
        self.deleted_index = None
        self.mode = tk.StringVar(value="Undo")
        self.build()
        self.refresh()

    def build(self):
        frame = ttk.Frame(self.root, padding=24)
        frame.pack(fill="both", expand=True)
        ttk.Label(frame, text="Undo Versus Confirm Simulator",
                  font=("Segoe UI", 17, "bold")).pack(anchor="w")
        ttk.Label(frame, text="Compare immediate deletion with an undo option against a confirmation-dialog flow.",
                  wraplength=650).pack(anchor="w", pady=(6, 16))
        mode_row = ttk.Frame(frame)
        mode_row.pack(fill="x", pady=5)
        ttk.Label(mode_row, text="Action mode:").pack(side="left")
        for value in ("Undo", "Confirm"):
            ttk.Radiobutton(mode_row, text=value, variable=self.mode, value=value).pack(side="left", padx=10)
        ttk.Label(frame, text="Sample items (select one to delete):").pack(anchor="w", pady=(12, 5))
        self.listbox = tk.Listbox(frame, height=8, font=("Segoe UI", 10), activestyle="dotbox")
        self.listbox.pack(fill="x")
        actions = ttk.Frame(frame)
        actions.pack(fill="x", pady=12)
        ttk.Button(actions, text="Delete selected", command=self.delete_selected).pack(side="left")
        self.undo_button = ttk.Button(actions, text="Undo deletion", command=self.undo, state="disabled")
        self.undo_button.pack(side="left", padx=8)
        ttk.Button(actions, text="Reset sample", command=self.reset).pack(side="right")
        self.status = tk.StringVar(value="Choose an item and compare the two action modes.")
        ttk.Label(frame, textvariable=self.status, wraplength=640).pack(anchor="w", pady=8)
        ttk.Label(frame, text="Undo mode: deletion happens immediately and can be reversed. Confirm mode: deletion proceeds only after confirmation.",
                  wraplength=640, foreground="#555").pack(anchor="w", pady=6)

    def refresh(self):
        self.listbox.delete(0, "end")
        for item in self.items:
            self.listbox.insert("end", item)
        self.undo_button.configure(state="normal" if self.deleted_item is not None else "disabled")

    def delete_selected(self):
        selection = self.listbox.curselection()
        if not selection:
            self.status.set("Select an item before choosing Delete selected.")
            return
        index = selection[0]
        item = self.items[index]
        if self.mode.get() == "Confirm":
            accepted = messagebox.askyesno("Confirm deletion", f"Delete '{item}'?")
            if not accepted:
                self.status.set("Deletion cancelled; the item remains in the list.")
                return
            self.items.pop(index)
            self.deleted_item = None
            self.deleted_index = None
            self.status.set(f"'{item}' deleted after confirmation. Undo is not available in Confirm mode.")
        else:
            self.deleted_item = self.items.pop(index)
            self.deleted_index = index
            self.status.set(f"'{item}' deleted immediately. Select Undo deletion to restore it.")
        self.refresh()

    def undo(self):
        if self.deleted_item is None:
            return
        index = min(self.deleted_index, len(self.items))
        self.items.insert(index, self.deleted_item)
        restored = self.deleted_item
        self.deleted_item = None
        self.deleted_index = None
        self.status.set(f"Undo complete: '{restored}' was restored.")
        self.refresh()

    def reset(self):
        self.items = self.original_items.copy()
        self.deleted_item = None
        self.deleted_index = None
        self.status.set("Sample list restored to its original state.")
        self.refresh()

if __name__ == "__main__":
    root = tk.Tk()
    UndoConfirmSimulator(root)
    root.mainloop()
