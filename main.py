import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import tkinter as tk
from tkinter import messagebox


#Linkleri çekme fonksiyonu
def get_links():
    try:
        url = "https://news.ycombinator.com/"
        response = requests.get(url)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        links = []
        for a_tag in soup.select(".titleline a")[:30]:
            full_url = urljoin(url, a_tag['href'])
            title = a_tag.text
            links.append(f"{title} - {full_url}")

        # Liste kutusunu temizle ve yeni linkleri ekle
        listbox.delete(0, tk.END)
        for link in links:
            listbox.insert(tk.END, link)

    except Exception as e:
        messagebox.showerror("Hata", str(e))

#Tkinter
root= tk.Tk()
root.geometry("800x500")
root.resizable(False, False)
root.title("Hacker News Scraper")


btn_fetch = tk.Button(root, text="Pull the links", command=get_links, font=("Arial", 12))
btn_fetch.pack(pady=10)

listbox = tk.Listbox(root, width=120, height=60, font=("Arial", 10))
listbox.pack(padx=20, pady=20)

root.mainloop()


