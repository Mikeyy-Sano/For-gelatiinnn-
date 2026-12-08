import streamlit as st
‎import random
‎
‎# 1. Clean, minimal setup
‎st.set_page_config(page_title="1st Monthsary | Gelatin", page_icon="🩵", layout="centered")
‎
‎st.title("🩵 Happy 1st Monthsary, Gelatin.")
‎st.caption("Yeah, I actually dusted off Python for this. Don't let it get to your head.")
‎
‎st.write("Pass the quick verification first:")
‎
‎# 2. Personalized Quiz Gate
‎q1 = st.text_input("1. What's our go-to drink?").strip().lower()
‎q2 = st.selectbox("2. Which comeback are we on right now?", [
‎    "Select...",
‎    "1st",
‎    "4th",
‎    "7th (you got it right)"
‎])
‎
‎if ("matcha" in q1) and (q2 == "7th (you got it right)"):
‎    st.success("Access granted. Happy 1st, Angel.")
‎    st.divider()
‎
‎    # 3. Interactive Tabs
‎    tab1, tab2, tab3 = st.tabs(["📄 Note", "🍵 Matcha Pass", "🎓 Reality Check"])
‎
‎    with tab1:
‎        st.subheader("To Angel,")
‎        st.write(
‎            "Happy 1st monthsary. I'm not really the super expressive or clingy type, "
‎            "and I know I can come off cold sometimes—even when I'm trying my best to match your energy in chat."
‎            "\n\n"
‎            "Six breakups later and we're still here on our 7th comeback, so clearly neither of us is going anywhere. "
‎            "Whenever things get heavy or you're feeling down, just remember I'm always around to listen and keep you steady. "
‎            "Stay strong, Gelatin."
‎        )
‎
‎    with tab2:
‎        st.subheader("Matcha Milktea Voucher")
‎        st.info("Valid for: **1 Matcha Milktea** (On me, either delivered or when we finally hang out).")
‎        if st.button("Claim"):
‎            st.toast("Screenshot this and send it to me.")
‎            st.write("Logged. Send the screenshot so I don't forget.")
‎
‎    with tab3:
‎        st.subheader("The High School Grind")
‎        st.write(
‎            "16 and 15, stuck in an LDR for now. We just have to get through high school first, "
‎            "then the distance won't be an issue anymore."
‎        )
‎        reminders = [
‎            "Don't overthink things today. You're doing great, Angel.",
‎            "If school or life gets exhausting, message me.I'm always here.",
‎            "High school is temporary. Just focus on finishing strong.",
‎            "7th comeback means no more quitting. Keep your head up, Gelatin.",
‎            "Go drink some water or grab a matcha and take a breather."
‎        ]
‎        if st.button("Tap if you're having a rough day"):
‎            st.write(f"> *{random.choice(reminders)}*")
‎
‎    st.divider()
‎
‎    # 4. Beginner Coding Peek
‎    with st.expander("See how this works (Python 101)"):
‎        st.write("Since you're just starting out with coding, this is the basic logic running this page:")
‎        st.code('''
‎drink = input("Go-to drink: ")
‎comeback = 7
‎
‎if "matcha" in drink and comeback == 7:
‎    print("Happy 1st Monthsary, Angel.")
‎        ''', language="python")
‎
‎elif q1 != "" or q2 != "Select...":
‎    st.warning("Wrong answer. Think green drink and our actual comeback count.")
‎
