import tkinter as tk


class JarvisGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("JARVIS V3")
        self.root.geometry("700x450")

        self.title = tk.Label(
            self.root,
            text="JARVIS V3",
            font=("Arial", 28)
        )
        self.title.pack(pady=20)

        self.status = tk.Label(
            self.root,
            text="JARVIS is ready",
            font=("Arial", 14)
        )
        self.status.pack(pady=10)

        self.output = tk.Text(
            self.root,
            height=15,
            width=75
        )
        self.output.pack(padx=20, pady=20)

    def write(self, text):
        self.output.insert(tk.END, text + "\n")
        self.output.see(tk.END)

    def set_status(self, text):
        self.status.config(text=text)

    def run(self):
        self.root.mainloop()


def start_gui():
    gui = JarvisGUI()
    gui.run()