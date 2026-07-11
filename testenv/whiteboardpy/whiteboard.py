import tkinter as tk

class Whiteboard(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Simple Whiteboard")
        self.geometry("800x600")
        self.canvas = tk.Canvas(self, bg="white", width=800, height=600)
        self.canvas.pack(fill=tk.BOTH, expand=True)
        self.old_x = None
        self.old_y = None
        # Bind mouse events but only mouse down not mouse move
        self.canvas.bind('<B1-Motion>', self.draw)
        self.canvas.bind('<ButtonRelease-1>', self.reset)

    def draw(self, event):
        if event.x < 0 or event.y < 0 or event.x > self.canvas.winfo_width() or event.y > self.canvas.winfo_height():
            return
        print("Event:", event)
        if self.old_x and self.old_y:
            self.canvas.create_line(self.old_x, self.old_y, event.x, event.y, width=3, fill='black', capstyle=tk.ROUND, smooth=True)
        self.old_x = event.x
        self.old_y = event.y

    def reset(self, event):
        self.old_x = None
        self.old_y = None

if __name__ == "__main__":
    app = Whiteboard()
    app.mainloop()