import tkinter as tk
from ttkbootstrap.widgets import ToolTip
from ttkbootstrap import Style

root = tk.Tk()

style = Style(theme="darkly")

default_size = "800x700"
intro = "Master you rudiments. Play randomized excersizes as fast and clean as you can to climb the leaderboard!"


root.title("Main Menu")
root.configure(background="black")

banner = tk.Label(root, text="FRUDIMENTS", font=("Helvetica", 30), anchor="center", fg="orange", bg="black")
banner.pack(pady= 15)

intro_label = tk.Label(root, text = intro, anchor="center", fg = "white", bg = "black", wraplength=800, justify="center", font= 20)
intro_label.pack(pady = (0, 35))

menu = tk.Frame(root, bg="black")
menu.pack(pady=20)

buttons = ["Learn", "Practice", "Excersizes", "Settings"]
hovers = ["Learn a new key, it's scale, traids, and arpeggios", "Practice the scales, traids, and arpeggios you've learned", "Practice/Compete in a variety of excersizes that test your mastery of the rudiments and control over your playing.", "Edit Settings"]
i = 0
for name in buttons:
    button = tk.Button(
        menu,
        text=name,
        font=("Helvetica", 18),
        width=20,
        height=2
    )
    button.pack(pady=5)
    ToolTip(button, text=hovers[i], position="center right", delay=300, wraplength=200, padding=10, bootstyle="secondary inverse")
    i+=1

exit_button = tk.Button(
    menu,
    text="Exit",
    command=root.destroy,
    width = 20,
    height = 2,
    font=("Helvetica", 18)
)

exit_button.pack(pady=5)

root.geometry(default_size)
root.minsize(800, 600)
root.mainloop()


# "Have you mastered your rudiments? Learn and practice your scales, triads, and arpeggios. Complete excersizes that employ them in different keys and patterns, all randomized to truly test your mastery. The faster and cleaner you play them, the more points you get. High scores will get you on the leaderboard for the excersize."