

import os
from tkinter import *
from tkinter import messagebox


# ---------- Post Class ----------
class Post:
    """Class to hold blog post data and save to file."""
    def __init__(self, username, title, content):
        self.username = username
        self.title = title
        self.content = content

    def save_to_file(self):
        """Save post details to a text file."""
        filename = f"{self.username}_{self.title}.txt"
        try:
            with open(filename, "w") as file:
                file.write(f"Author: {self.username}\n")
                file.write(f"Title: {self.title}\n\n")
                file.write(self.content)
            messagebox.showinfo("Success", "Post saved successfully.")
        except Exception as e:
            messagebox.showerror("Error", f"Unable to save post.\n{e}")


# ---------- Main Application Class ----------
class MiniBlogApp:
    def __init__(self, root):
        self.root = root
        self.root.title("MiniBlog")
        self.root.geometry("500x500")

        # ---------- Labels and Input Fields ----------
        Label(root, text="MiniBlog Application", font=("Arial", 16, "bold")).pack(pady=10)

        Label(root, text="Enter your name:").pack()
        self.name_entry = Entry(root, width=40)
        self.name_entry.pack(pady=5)

        Label(root, text="Enter post title:").pack()
        self.title_entry = Entry(root, width=40)
        self.title_entry.pack(pady=5)

        Label(root, text="Write your post:").pack()
        self.content_text = Text(root, width=50, height=10)
        self.content_text.pack(pady=5)

        # ---------- Buttons ----------
        Button(root, text="Save Post", command=self.save_post).pack(pady=5)
        Button(root, text="View Saved Posts", command=self.load_posts).pack(pady=5)

        # ---------- Listbox for Saved Posts ----------
        Label(root, text="Saved Posts:").pack()
        self.post_listbox = Listbox(root, width=60, height=8)
        self.post_listbox.pack(pady=5)

        Button(root, text="View Selected Post", command=self.view_selected_post).pack(pady=5)

    # ---------- Function to Save Post ----------
    def save_post(self):
        username = self.name_entry.get().strip()
        title = self.title_entry.get().strip()
        content = self.content_text.get("1.0", END).strip()

        # Validation for empty fields
        if username == "" or title == "" or content == "":
            messagebox.showwarning("Warning", "All fields are required.")
            return

        post = Post(username, title, content)
        post.save_to_file()

        # Clear input fields
        self.name_entry.delete(0, END)
        self.title_entry.delete(0, END)
        self.content_text.delete("1.0", END)

        # Refresh post list
        self.load_posts()

    # ---------- Function to Load All Saved Posts ----------
    def load_posts(self):
        self.post_listbox.delete(0, END)
        files = [f for f in os.listdir() if f.endswith(".txt")]

        if not files:
            messagebox.showinfo("Info", "No saved posts found.")
        else:
            for file in files:
                self.post_listbox.insert(END, file)

    # ---------- Function to View Selected Post ----------
    def view_selected_post(self):
        try:
            selected_file = self.post_listbox.get(ACTIVE)
            if not selected_file:
                messagebox.showwarning("Warning", "Please select a post first.")
                return

            with open(selected_file, "r") as file:
                content = file.read()

            messagebox.showinfo("Post Content", content)

        except FileNotFoundError:
            messagebox.showerror("Error", "File not found.")
        except Exception as e:
            messagebox.showerror("Error", f"Unable to read file.\n{e}")


# ---------- Main Program ----------
if __name__ == "__main__":
    root = Tk()
    app = MiniBlogApp(root)
    root.mainloop()
