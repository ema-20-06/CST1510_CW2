"""
main.py - Week 11/12: the Home page with Visual CAPTCHA Verification.

Run it: streamlit run main.py
"""

import io
import random
import streamlit as st
from PIL import Image, ImageDraw, ImageFont

from app_model.db import DatabaseManager, connect_database
from app_model.schema import create_user_table
from app_model.session import init_session, log_in, log_out
from app_model.users import get_user, login_user, register_user

st.set_page_config(page_title="GLOBAL COVID-19 DATA EXPLORER", layout="wide")
init_session()

db_manager = DatabaseManager()
conn = db_manager.connect()
create_user_table(conn)


def generate_captcha_code(length=6):
    """Generate a random mix of uppercase letters and digits (excluding confusing characters like O/0/I/1)."""
    chars = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"
    return "".join(random.choices(chars, k=length))


def create_captcha_image(code):
    """Draw the code onto a noisy image with tilted/shifted characters."""
    width, height = 240, 80
    image = Image.new("RGB", (width, height), color=(240, 242, 246))
    draw = ImageDraw.Draw(image)

    # The random background noise lines
    for _ in range(8):
        x1, y1 = random.randint(0, width), random.randint(0, height)
        x2, y2 = random.randint(0, width), random.randint(0, height)
        color = (random.randint(120, 200), random.randint(120, 200), random.randint(120, 200))
        draw.line([(x1, y1), (x2, y2)], fill=color, width=2)

    # The random background dots
    for _ in range(120):
        x, y = random.randint(0, width), random.randint(0, height)
        draw.point((x, y), fill=(random.randint(100, 180), random.randint(100, 180), random.randint(100, 180)))

    # Load a scalable font (fallback to default if unavailable)
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 36)
    except Exception:
        try:
            font = ImageFont.truetype("DejaVuSans-Bold.ttf", 36)
        except Exception:
            font = ImageFont.load_default()

    # Draw each character at a slightly tilted angle and varied vertical position
    x_offset = 20
    for char in code:
        char_img = Image.new("RGBA", (45, 55), (0, 0, 0, 0))
        char_draw = ImageDraw.Draw(char_img)
        text_color = (random.randint(10, 90), random.randint(10, 90), random.randint(10, 90))
        char_draw.text((8, 5), char, font=font, fill=text_color)

        # Rotate character randomly between -25 and +25 degrees
        rotated = char_img.rotate(random.randint(-25, 25), expand=True, resample=Image.BICUBIC)
        y_offset = random.randint(10, 25)
        image.paste(rotated, (x_offset, y_offset), rotated)
        x_offset += 33

    buf = io.BytesIO()
    image.save(buf, format="PNG")
    return buf.getvalue()


# Keep track of the pending verification step before full login
if "pending_user" not in st.session_state:
    st.session_state["pending_user"] = None
    st.session_state["captcha_code"] = ""
    st.session_state["captcha_img"] = None

conn = connect_database()
create_user_table(conn)

st.title("GLOBAL COVID-19 DATA EXPLORER")

#Fully logged in 
if st.session_state["logged_in"]:
    st.success(f"Welcome, **{st.session_state['username']}**!")
    st.write("Use the menu on the left: **Data**, **Dashboard**, **Manage**, **Ask AI**.")
    if st.button("Log out"):
        log_out()
        st.rerun()

#Password verified -> waiting for visual CAPTCHA code
elif st.session_state["pending_user"] is not None:
    st.subheader("Security Verification")
    st.write("Please type the characters shown in the image below to complete your login:")

    st.image(st.session_state["captcha_img"], width=240)

    if st.button("↻ New Image"):
        new_code = generate_captcha_code()
        st.session_state["captcha_code"] = new_code
        st.session_state["captcha_img"] = create_captcha_image(new_code)
        st.rerun()

    with st.form("captcha_form"):
        entered_code = st.text_input("Enter the characters (not case-sensitive)")
        verify_btn = st.form_submit_button("Verify")

    if verify_btn:
        if entered_code.strip().upper() == st.session_state["captcha_code"]:
            username, role = st.session_state["pending_user"]
            st.session_state["pending_user"] = None
            st.session_state["captcha_code"] = ""
            st.session_state["captcha_img"] = None
            log_in(username, role)
            st.rerun()
        else:
            st.error("Incorrect characters. A new challenge has been generated—please try again.")
            new_code = generate_captcha_code()
            st.session_state["captcha_code"] = new_code
            st.session_state["captcha_img"] = create_captcha_image(new_code)
            st.rerun()

    if st.button("Cancel"):
        st.session_state["pending_user"] = None
        st.session_state["captcha_code"] = ""
        st.session_state["captcha_img"] = None
        st.rerun()

else:
    login_tab, register_tab = st.tabs(["Log in", "Register"])

    with login_tab:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Log in")
        if submitted:
            ok, message = login_user(conn, username, password)
            if ok:
                user = get_user(conn, username.strip())
                code = generate_captcha_code()
                st.session_state["pending_user"] = (user[1], user[3])
                st.session_state["captcha_code"] = code
                st.session_state["captcha_img"] = create_captcha_image(code)
                st.rerun()
            else:
                st.error(message)

    with register_tab:
        with st.form("register_form"):
            new_name = st.text_input("Choose a username")
            new_password = st.text_input("Choose a password (8+ characters)", type="password")
            confirm = st.text_input("Confirm password", type="password")
            registered = st.form_submit_button("Register")
        if registered:
            if new_password != confirm:
                st.error("The two passwords do not match.")
            else:
                ok, message = register_user(conn, new_name, new_password)
                if ok:
                    st.success(message)
                else:
                    st.error(message)

db_manager.close()

