from tkinter import *
from tkinter import messagebox
import os


# ---------------- USER CLASS ----------------
class User:
    def __init__(self, username):
        self.username = username


# ---------------- POST CLASS ----------------
class Post:
    def __init__(self, user, title, content):
        self.user = user
        self.title = title
        self.content = content

    # Save post to file
    def save_post(self):
        filename = f"{self.user.username}_{self.title}.txt"

        try:
            with open(filename, "w") as file:
                file.write(f"Author: {self.user.username}\n")
                file.write(f"Title: {self.title}\n\n")
                file.write(self.content)

            messagebox.showinfo("Success", "Post saved successfully!")

        except Exception as e:
            messagebox.showerror("Error", f"Error saving file:\n{e}")

    # Read post from file
    @staticmethod
    def read_post(filename):
        try:
            with open(filename, "r") as file:
                return file.read()

        except FileNotFoundError:
            messagebox.showerror("Error", "File not found!")
            return ""


# ---------------- GUI FUNCTIONS ----------------

# Save button function
def save_blog():
    username = entry_name.get()
    title = entry_title.get()
    content = text_content.get("1.0", END).strip()

    # Validation
    if username == "" or title == "" or content == "":
        messagebox.showwarning("Warning", "All fields are required!")
        return

    user = User(username)
    post = Post(user, title, content)

    post.save_post()

    refresh_post_list()


# Load list of saved posts
def refresh_post_list():
    listbox_posts.delete(0, END)

    files = [file for file in os.listdir() if file.endswith(".txt")]

    for file in files:
        listbox_posts.insert(END, file)


# View selected post
def view_post():
    selected = listbox_posts.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Please select a post!")
        return

    filename = listbox_posts.get(selected[0])

    content = Post.read_post(filename)

    text_view.delete("1.0", END)
    text_view.insert(END, content)


# ---------------- MAIN WINDOW ----------------
root = Tk()
root.title("MiniBlog Application")
root.geometry("700x600")
root.config(bg="lightblue")


# ---------------- CREATE POST SECTION ----------------
Label(root, text="MiniBlog App", font=("Arial", 20, "bold"),
      bg="lightblue").pack(pady=10)

Label(root, text="User Name:", bg="lightblue",
      font=("Arial", 12)).pack()

entry_name = Entry(root, width=40)
entry_name.pack(pady=5)

Label(root, text="Post Title:", bg="lightblue",
      font=("Arial", 12)).pack()

entry_title = Entry(root, width=40)
entry_title.pack(pady=5)

Label(root, text="Post Content:", bg="lightblue",
      font=("Arial", 12)).pack()

text_content = Text(root, width=60, height=10)
text_content.pack(pady=5)

Button(root, text="Save Post", bg="green", fg="white",
       font=("Arial", 12), command=save_blog).pack(pady=10)


# ---------------- VIEW POSTS SECTION ----------------
Label(root, text="Saved Posts", bg="lightblue",
      font=("Arial", 14, "bold")).pack()

listbox_posts = Listbox(root, width=50, height=8)
listbox_posts.pack(pady=5)

Button(root, text="View Selected Post",
       command=view_post,
       bg="blue",
       fg="white",
       font=("Arial", 12)).pack(pady=5)

text_view = Text(root, width=70, height=10)
text_view.pack(pady=10)


# Load posts when app starts
refresh_post_list()

root.mainloop()