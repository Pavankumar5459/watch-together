import streamlit as st
import time
import json
import os
from streamlit_autorefresh import st_autorefresh

st.set_page_config(page_title="Watch Together", layout="centered")

STATE_FILE = "room_state.json"

def load_state():
    if not os.path.exists(STATE_FILE):
        return {"playing": False, "time": 0, "updated": time.time()}
    with open(STATE_FILE, "r") as f:
        return json.load(f)

def save_state(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f)

st.title("🎬 Watch Together")
st.write("Upload the same video on both laptops and use the same room.")

room = st.text_input("Room name", value="pavan-room")
video_file = st.file_uploader("Upload video", type=["mp4", "mov", "mkv"])

st_autorefresh(interval=2000, key="refresh")

state = load_state()

if video_file:
    st.video(video_file)

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("▶️ Play"):
            state = {"playing": True, "time": state.get("time", 0), "updated": time.time()}
            save_state(state)

    with col2:
        if st.button("⏸ Pause"):
            state = {"playing": False, "time": state.get("time", 0), "updated": time.time()}
            save_state(state)

    with col3:
        new_time = st.number_input("Seek seconds", min_value=0, value=int(state.get("time", 0)))
        if st.button("⏩ Sync Time"):
            state = {"playing": state.get("playing", False), "time": new_time, "updated": time.time()}
            save_state(state)

    st.info(f"Room: {room} | Playing: {state['playing']} | Time: {state['time']} sec")
else:
    st.warning("Upload the same video file on both laptops.")
