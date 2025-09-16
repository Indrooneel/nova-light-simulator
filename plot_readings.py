import json
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px
import os

# Load readings from JSON with error handiling
def load_readings(path="readings.json"):
    if not os.path.exists(path):
        print("⚠️ File not found:", path)
        print("👉 Please run: python nova_lab.py --log")
        return pd.DataFrame()  # return empty

    try:
        with open(path, "r") as f:
            data = json.load(f)
        if not data:
            print("⚠️ JSON is empty!")
            return pd.DataFrame()
        return pd.DataFrame(data)
    except json.JSONDecodeError:
        print("❌ JSON file is corrupted or not valid.")
        return pd.DataFrame()

def plot_with_seaborn(df): # we define the seaborn section here
    sns.set(style="darkgrid")
    plt.figure(figsize=(10, 5))
    sns.lineplot(x="timestamp", y="delay_seconds", data=df, marker="o")
    plt.xticks(rotation=45)
    plt.title("Light Speed Delay Over Time (Seaborn)")
    plt.tight_layout()
    plt.show()

def plot_with_plotly(df):
    try: # we define the ploty section here 
        fig = px.line(df, x="timestamp", y="delay_seconds",
                    title="Light Speed Delay Over Time (Plotly)",
                    markers=True)
        fig.update_layout(xaxis_title="Time", yaxis_title="Delay (s)")
        fig.show()
    except ImportError as ie: # this is to catch the error in the ploty section 
        print("⚠️ Plotly failed to render (missing nbformat?). Try: pip install nbformat")
        print("Error:", str(ie))
    except Exception as e:
        print("❌ Plotly failed:", str(e))


def main(): # this is where we load the whole system
    df = load_readings()
    if df.empty:
        print("❌ No data to plot. Aborting.")
        return
    print(df.head())  # Show sample data
    plot_with_seaborn(df)
    plot_with_plotly(df)

if __name__ == "__main__": # expecting errors and catching it 
    try:
        main()
    except Exception as e:
        print("❌ Unexpected error:", str(e))