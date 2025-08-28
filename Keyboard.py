import tkinter as tk

class VirtualKeyboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Virtual Keyboard")
        self.root.geometry("1000x400")
        self.shift = False
        self.caps = False

        self.output = tk.Text(root, font=("Arial", 16), height=5, width=80)
        self.output.pack(pady=10)

        # Key Layout
        self.keys = [
            ["`","1","2","3","4","5","6","7","8","9","0","-","=","Backspace"],
            ["Tab","q","w","e","r","t","y","u","i","o","p","[","]","\\"],
            ["CapsLock","a","s","d","f","g","h","j","k","l",";","'","Enter"],
            ["Shift","z","x","c","v","b","n","m",",",".","/","Shift"],
            ["Space"]
        ]

        self.special_keys = {"Backspace","Enter","Tab","Shift","CapsLock","Space"}
        self.create_keys()

    def create_keys(self):
        for row in self.keys:
            frame = tk.Frame(self.root)
            frame.pack(pady=3)
            for key in row:
                color = "lightblue" if key not in self.special_keys else "orange"
                width = 7 if key not in self.special_keys else 10
                if key=="Space":
                    width = 50
                btn = tk.Button(frame, text=key, width=width, height=2, bg=color,
                                command=lambda k=key: self.press(k))
                btn.pack(side=tk.LEFT, padx=2)

    def press(self, key):
        if key == "Backspace":
            content = self.output.get("1.0", tk.END)[:-2]
            self.output.delete("1.0", tk.END)
            self.output.insert(tk.END, content)
        elif key == "Enter":
            self.output.insert(tk.END, "\n")
        elif key == "Tab":
            self.output.insert(tk.END, "\t")
        elif key == "Space":
            self.output.insert(tk.END, " ")
        elif key == "Shift":
            self.shift = not self.shift
        elif key == "CapsLock":
            self.caps = not self.caps
        else:
            char = key
            if self.shift or self.caps:
                char = char.upper()
            self.output.insert(tk.END, char)
            if self.shift:
                self.shift = False

# Main
root = tk.Tk()
vk = VirtualKeyboard(root)
root.mainloop()
