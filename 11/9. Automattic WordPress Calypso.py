import tkinter as tk
import requests
import json

def get_rep():
    rep_name = name_git.get()
    
    url = f"https://api.github.com/repos/{rep_name}"
    
    repo_res = requests.get(url, timeout=15)
    repo_res.raise_for_status()

    repo_data = repo_res.json()
    
    owner = repo_data["owner"]["login"]
    
    user_url = f"https://api.github.com/users/{owner}"

    user_res = requests.get(user_url, timeout=15)
    user_res.raise_for_status()

    user_data = user_res.json()

    result = {
        "company": user_data["company"],
        "created_at": user_data["created_at"],
        "email": user_data["email"],
        "id": user_data["id"],
        "name": user_data["name"],
        "url": user_data["url"]
    }

    filename = owner + ".json"

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(result, file, indent=4, ensure_ascii=False)

oko = tk.Tk()

oko.title("Json")
oko.geometry("400x200")
oko.resizable(False,False)
oko.configure(bg="#bbbbbb")

name_git = tk.Entry()
name_git.place(x=120,y=60,width = 160,height = 20)

but_git= tk.Button(oko, text="Получить информацию",command = get_rep )
but_git.place(x=120,y=90,width = 160,height = 25)

oko.mainloop()
