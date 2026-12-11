import os

import httpx
import streamlit as st


st.set_page_config(page_title="Quest Manager", page_icon="❤️", layout="centered")

api_url = st.sidebar.text_input(
    "FastAPI URL",
    value=os.getenv("QUEST_API_URL", "http://127.0.0.1:8000"),
).rstrip("/")
st.sidebar.caption("Start the FastAPI backend before using the quest forms.")

st.title("Quest Manager")
st.caption("Create a quest, then look it up by its ID.")

create_column, lookup_column = st.columns(2)

with create_column:
    with st.container(border=True):
        st.subheader("Create a quest")
        with st.form("create_quest"):
            hearts = st.selectbox("Hearts", options=[1, 2, 3], index=1)
            create_submitted = st.form_submit_button(
                "Create quest", type="primary", use_container_width=True
            )

        if create_submitted:
            try:
                response = httpx.post(
                    f"{api_url}/quests", json={"hearts": hearts}, timeout=5.0
                )
                if response.is_success:
                    result = response.json()
                    quest = result["quest"]
                    st.success("Quest created!")
                    st.write(f"**Hearts:** {quest['hearts']} ❤️")
                    st.code(quest["quest_id"], language=None)
                    st.caption("Copy this ID to look up your quest.")
                else:
                    st.error(
                        f"API error ({response.status_code}): {response.text}"
                    )
            except httpx.RequestError as error:
                st.error(f"Could not reach the FastAPI backend: {error}")

with lookup_column:
    with st.container(border=True):
        st.subheader("Find a quest")
        with st.form("get_quest"):
            quest_id = st.text_input("Quest ID")
            lookup_submitted = st.form_submit_button(
                "Find quest", use_container_width=True
            )

        if lookup_submitted:
            if not quest_id.strip():
                st.warning("Enter a quest ID.")
            else:
                try:
                    response = httpx.get(
                        f"{api_url}/quests/{quest_id.strip()}", timeout=5.0
                    )
                    if response.is_success:
                        quest = response.json()
                        st.success("Quest found!")
                        st.write(f"**Hearts:** {quest['hearts']} ❤️")
                        st.code(quest["quest_id"], language=None)
                    elif response.status_code == 404:
                        st.error("Quest not found. Check the ID and try again.")
                    else:
                        st.error(
                            f"API error ({response.status_code}): {response.text}"
                        )
                except httpx.RequestError as error:
                    st.error(f"Could not reach the FastAPI backend: {error}")
