"""Run the FreshTrack graphical interface."""
import tkinter as tk
from FreshTrackGUI import FreshTrackGUI

def main():
    root = tk.Tk()
    FreshTrackGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
