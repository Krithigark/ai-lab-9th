import pandas as pd
import matplotlib.pyplot as plt
from tkinter import Tk, filedialog

root = Tk()
root.withdraw()

file_path = filedialog.askopenfilename(
    filetypes=[("CSV Files", "*.csv")]
)

if file_path:
    df = pd.read_csv(file_path)
    print(df.head())

    print("Dataset loaded successfully!")
else:
    print("No file selected")
