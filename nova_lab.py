import streamlit as st
import json
import numpy as np
from datetime import datetime
from plot_readings import load_readings, plot_with_seaborn, plot_with_plotly
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd




def clear_log(path="readings.json"): # we define the clear block 
    with open(path, "w") as f:
        json.dump([], f)



def simulate_delay(distance_meters,noise_level):
    c = 3e8  # Speed of light (m/s)
    ideal_delay = (2 * distance_meters) / c
    noise = np.random.normal(0, noise_level)  # add very small noise
    return ideal_delay + noise

def log_reading(delay, path="readings.json"):
    entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "delay_seconds": delay
    }

    # Load existing logs or start fresh
    try:
        with open(path, "r") as f:
            data = json.load(f)
    except FileNotFoundError:
        print("File not found making a new one")# error checker
        data = []

    data.append(entry)

    with open(path, "w") as f:
        json.dump(data, f, indent=2)



st.title("🚀 Nova Lab: Light Speed Simulator") # we define the stream lite section

distance = st.slider("Select Distance (in meters)", 1, 1000, 100,help="Round-trip distance in meters")
noise = st.slider("Select Noise Level (std dev)", 0, 1000, 1,help="Standard deviation in nanoseconds") * 1e-9
count = st.number_input("Number of Readings", 1, 1000, 100)




if st.button("📡 Simulate and Log"):
    try:
        for _ in range(count):
            delay = simulate_delay(distance, noise)
            log_reading(delay)
        st.success(f"✅ Logged {count} readings with noise={noise:.1e}s")
    except Exception as e:
        st.error(f"❌ Error while simulating and logging: {str(e)}")#error check 

try :
     with open("readings.json", "r") as f:
        preview = json.load(f)[-5:]
        st.write("📄 Last 5 Entries:")
        st.json(preview)
except FileNotFoundError:
    st.warning("⚠️ No log file found yet. Try simulating some readings first.")
except Exception as e:
    st.error(f"❌ Could not read log file: {str(e)}")#error check 


st.markdown("---")
st.subheader("📉 Delay Graph (Of the last Readings)")

df = load_readings() # we load the data 
try:
    if not df.empty:
        df["timestamp"] = pd.to_datetime(df["timestamp"])
        df["delay_seconds"] = df["delay_seconds"].astype(float)
        last_100 = df.tail(100)

        # Seaborn graph as static image
        fig, ax = plt.subplots()
        sns.lineplot(data=last_100, x="timestamp", y="delay_seconds", ax=ax, marker='o')
        ax.set_title("Light Speed Delay Over Time")
        ax.set_xlabel("Time")
        ax.set_ylabel("Delay (s)")
        ax.tick_params(axis='x', rotation=45)
        st.pyplot(fig)

       
    else:
        st.warning("No valid data to plot.")
except ImportError as ie: 
    st.error("Error:", str(ie))
except Exception as e:
    st.error(f"❌ We encountered an error: {str(e)}")# error check 

df.to_csv("export.csv")# helps in working with the csv file you can save the data in csv
try:
    with open("export.csv", "r") as f:
        csv_data = f.read()

    st.download_button("📥 Download CSV", data=csv_data, file_name="nova_log.csv")

except Exception as e:
    st.error(f"❌ We encountered an error: {str(e)}")# error check 
    


if st.button("🗑️ Clear Log"): # called to clear the tags 
    try:
        clear_log()
        st.success("🧹 Log file cleared successfully!")
    except Exception as e:
        st.error(f"Error clearing log: {str(e)}")
