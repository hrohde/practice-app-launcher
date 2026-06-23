
import tkinter as tk

def main():
    window = tk.Tk()
    window.title("Practice App")
    window.geometry("300x150")
    window.lift()
    window.attributes('-topmost', True)
    window.after_idle(window.attributes, '-topmost', False)
    label = tk.Label(window, text="Hello! This is a test app.", font=("Arial", 14))
    label.pack(expand=True)
    window.mainloop()

if __name__ == "__main__":
    main()

