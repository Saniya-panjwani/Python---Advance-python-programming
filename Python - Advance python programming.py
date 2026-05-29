from tkinter import *
from tkinter import messagebox


class User:
    def __init__(self, name):
        self.name = name


class Post:
    def __init__(self, title, content):
        self.title = title
        self.content = content


def save_post():
    name = name_entry.get()
    title = title_entry.get()
    content = content_text.get("1.0", END)

    if name == "" or title == "" or content.strip() == "":
        messagebox.showerror("Error", "Please fill all fields")
        return

    user = User(name)
    post = Post(title, content)

    filename = user.name + "_" + post.title + ".txt"

    try:
        file = open(filename, "w")
        file.write("Author: " + user.name + "\n")
        file.write("Title: " + post.title + "\n\n")
        file.write(post.content)
        file.close()

        messagebox.showinfo("Success", "Post Saved")

    except:
        messagebox.showerror("Error", "Could not save file")


def view_post():
    filename = file_entry.get()

    if filename == "":
        messagebox.showerror("Error", "Enter file name")
        return

    try:
        file = open(filename, "r")
        data = file.read()
        file.close()

        messagebox.showinfo("Post Content", data)

    except:
        messagebox.showerror("Error", "File not found")


root = Tk()
root.title("MiniBlog")
root.geometry("600x500")

Label(root, text="User Name").pack()

name_entry = Entry(root, width=40)
name_entry.pack()

Label(root, text="Post Title").pack()

title_entry = Entry(root, width=40)
title_entry.pack()

Label(root, text="Post Content").pack()

content_text = Text(root, height=8, width=50)
content_text.pack()

Button(root, text="Save Post", command=save_post).pack(pady=10)

Label(root, text="Enter File Name to View").pack()

file_entry = Entry(root, width=40)
file_entry.pack()

Button(root, text="View Post", command=view_post).pack(pady=10)

display_text = Text(root, height=10, width=50)
display_text.pack()

root.mainloop()
