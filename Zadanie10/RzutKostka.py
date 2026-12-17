import tkinter as tk
import random

okno = tk.Tk()
okno.title("Kostka")
okno.geometry("250x350")

kostki = ["⚀", "⚁", "⚂", "⚃", "⚄", "⚅"]
animacja_id = None


def rzuc():
    global animacja_id
    if animacja_id is not None:
        okno.after_cancel(animacja_id)

    kroki = 7 # ile razy zmieni się ścianka podczas animacji
    opoznienie_ms = 65 # odstęp między klatkami

    def krok(pozostale):
        global animacja_id
        wynik = random.randint(0, 5)
        etykieta.config(text=kostki[wynik])
        liczba.config(text=f"{wynik + 1}")

        if pozostale > 1:
            animacja_id = okno.after(opoznienie_ms, lambda: krok(pozostale - 1))
        else:
            animacja_id = None

    krok(kroki)


etykieta = tk.Label(okno, text="⚀", font=("Arial", 100))
etykieta.pack(pady=20)

liczba = tk.Label(okno, text="1", font=("Arial", 20))
liczba.pack()

tk.Button(okno, text="Rzuć", command=rzuc, font=("Arial", 14)).pack(pady=20)

okno.mainloop()