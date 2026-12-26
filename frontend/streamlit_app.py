import requests
import streamlit as st

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="AI Support Assistant", page_icon="🤖")

if "token" not in st.session_state:
    st.session_state.token = None
    st.session_state.messages = []


def call_api(path, data, token=None):
    headers = {"Authorization": f"Bearer {token}"} if token else {}
    try:
        return requests.post(f"{API_URL}{path}", json=data, headers=headers, timeout=120)
    except requests.RequestException:
        st.error("Server is not responding. Please try again.")
        st.stop()


# ---------- Login / Register ----------
if not st.session_state.token:
    _, center, _ = st.columns([1, 3, 1])

    with center:
        st.markdown("<h1 style='text-align:center'>🤖 AI Support</h1>", unsafe_allow_html=True)
        st.markdown(
            "<p style='text-align:center;color:gray'>Enterprise AI Support & Automation System</p>",
            unsafe_allow_html=True,
        )

        login_tab, register_tab = st.tabs(["🔐 Login", "📝 Register"])

        with login_tab:
            with st.form("login"):
                email = st.text_input("Email", placeholder="you@company.com")
                password = st.text_input("Password", type="password")
                submitted = st.form_submit_button("Login", type="primary", width="stretch")

            if submitted:
                response = call_api("/auth/login", {"email": email, "password": password})
                if response.status_code == 200:
                    st.session_state.token = response.json()["access_token"]
                    st.rerun()
                else:
                    st.error("Invalid email or password")

        with register_tab:
            with st.form("register"):
                name = st.text_input("Full name")
                new_email = st.text_input("Email", placeholder="you@company.com")
                new_password = st.text_input("Password (minimum 8 characters)", type="password")
                registered = st.form_submit_button("Create account", type="primary", width="stretch")

            if registered:
                response = call_api(
                    "/auth/register",
                    {"full_name": name, "email": new_email, "password": new_password},
                )
                if response.status_code == 201:
                    st.success("Account created. Please login.")
                elif response.status_code == 409:
                    st.error("Email already registered")
                else:
                    st.error("Please check your name, email and password")
    st.stop()


# ---------- Chat ----------
with st.sidebar:
    st.header("🤖 AI Support")
    st.caption("Ask about VPN, password and other IT issues.")
    if st.button("Logout", width="stretch"):
        st.session_state.token = None
        st.session_state.messages = []
        st.rerun()

st.title("How can I help you?")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["text"])

question = st.chat_input("Type your question")

if question:
    st.session_state.messages.append({"role": "user", "text": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.spinner("Thinking..."):
        response = call_api("/documents/ask", {"question": question}, st.session_state.token)

    if response.status_code == 401:
        st.session_state.token = None
        st.rerun()

    if response.status_code != 200:
        st.error("Something went wrong. Please try again.")
        st.stop()

    data = response.json()
    answer = data["answer"]
    if data.get("ticket_created"):
        answer += f"\n\n🎫 Ticket #{data['ticket_id']} created."
    elif data.get("duplicate"):
        answer += f"\n\n🔁 Ticket #{data['ticket_id']} already exists."

    st.session_state.messages.append({"role": "assistant", "text": answer})
    with st.chat_message("assistant"):
        st.markdown(answer)