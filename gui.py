import tkinter as tk

class HeightApp:
    def __init__(self, start_cb, stop_cb, save_cb, exit_cb, bg="#2E4053", btn="#1ABC9C", fg="#FFFFFF"):
        self.root = tk.Tk()
        self.root.title("Height Measurement App")
        self.root.geometry("400x300")
        self.root.configure(bg=bg)

        self.start_cb = start_cb
        self.stop_cb = stop_cb
        self.save_cb = save_cb
        self.exit_cb = exit_cb

        # Nút Start
        self.start_btn = tk.Button(self.root, text="Start", command=self.start_cb,
                                   bg=btn, fg=fg, width=10, height=2)
        self.start_btn.grid(row=0, column=0, padx=20, pady=20)

        # Nút Stop
        self.stop_btn = tk.Button(self.root, text="Stop", command=self.stop_cb,
                                  bg=btn, fg=fg, width=10, height=2)
        self.stop_btn.grid(row=0, column=1, padx=20, pady=20)

        # Nút Save
        self.save_btn = tk.Button(self.root, text="Save", command=self.save_cb,
                                  bg=btn, fg=fg, width=10, height=2)
        self.save_btn.grid(row=1, column=0, padx=20, pady=20)

        # Nút Exit
        self.exit_btn = tk.Button(self.root, text="Exit", command=self.exit_cb,
                                  bg=btn, fg=fg, width=10, height=2)
        self.exit_btn.grid(row=1, column=1, padx=20, pady=20)

    def run(self):
        self.root.mainloop()
