import streamlit as st

from analyzer import analyze_password
from breach_checker import check_password_breach
from generator import generate_password
from hash_utils import hash_password
from pdf_report import create_pdf_report


st.title("🔐 Password Security Analyzer")

password = st.text_input(
    "Enter your password",
    type="password"
)


if st.button("Analyze Password"):

    if not password:
        st.warning("Please enter a password.")

    else:
        # ---------------- PASSWORD ANALYSIS ----------------

        result = analyze_password(password)

        st.subheader("📊 Analysis Result")

        col1, col2 = st.columns(2)

        with col1:
            st.write("📏 **Password Length:**", result["length"])
            st.write("🔠 **Uppercase:**", result["has_upper"])
            st.write("🔡 **Lowercase:**", result["has_lower"])

        with col2:
            st.write("🔢 **Numbers:**", result["has_digit"])
            st.write("🔣 **Special Characters:**", result["has_special"])

        st.metric(
            "🔐 Security Score",
            f'{result["score"]}/5'
        )

        # Password Strength
        if result["score"] == 5:
            st.success("🟢 Password Strength: Strong")

        elif result["score"] >= 3:
            st.warning("🟡 Password Strength: Medium")

        else:
            st.error("🔴 Password Strength: Weak")


        # ---------------- BREACH CHECK ----------------

        st.subheader("🚨 Password Breach Check")

        breach_count = check_password_breach(password)

        if breach_count is None:

            st.error("⚠️ Unable to check breach status.")

        elif breach_count == 0:

            st.metric(
                "🚨 Known Breach Count",
                "0"
            )

            st.success(
                "✅ This password was not found in known breaches."
            )

        else:

            st.metric(
                "🚨 Known Breach Count",
                f"{breach_count:,}"
            )

            st.error(
                f"🚨 This password has appeared in "
                f"{breach_count:,} known breaches!"
            )


        # ---------------- FINAL SECURITY STATUS ----------------

        st.subheader("🛡️ Final Security Status")

        if breach_count is None:

            st.warning(
                "⚠️ Security status could not be determined."
            )

        elif breach_count > 0:

            st.error(
                f"🔴 COMPROMISED — This password was found in "
                f"{breach_count:,} known breaches."
            )

        elif result["score"] <= 2:

            st.error(
                "🔴 HIGH RISK — Password is too weak."
            )

        elif result["score"] <= 4:

            st.warning(
                "🟡 RISKY — Improve your password security."
            )

        else:

            st.success(
                "🟢 SAFE — Strong password and no known breach found."
            )


        # ---------------- SECURITY RECOMMENDATIONS ----------------

        st.subheader("💡 Security Recommendations")

        if breach_count is not None and breach_count > 0:

            st.write(
                "🔴 Do not use this password. "
                "It has appeared in known data breaches."
            )

            st.write(
                "🔑 Create a completely new and unique password."
            )

        elif result["score"] < 5:

            st.write(
                "⚠️ Improve the password by following these recommendations:"
            )

            if not result["has_upper"]:
                st.write("• Add at least one uppercase letter.")

            if not result["has_lower"]:
                st.write("• Add at least one lowercase letter.")

            if not result["has_digit"]:
                st.write("• Add at least one number.")

            if not result["has_special"]:
                st.write("• Add at least one special character.")

            if result["length"] < 8:
                st.write("• Use at least 8 characters.")

        else:

            st.write(
                "✅ Your password follows all basic security rules."
            )

            st.write(
                "🔐 Make sure you do not reuse this password on other accounts."
            )


        # ---------------- SHA-256 HASH ----------------

        st.subheader("🔒 SHA-256 Password Hash")

        hashed_password = hash_password(password)

        st.code(hashed_password)


        # ---------------- PDF REPORT ----------------

        st.subheader("📄 Security Report")

        if breach_count is None:

            breach_status = "Unable to check breach status."

        elif breach_count == 0:

            breach_status = "Not found in known breaches."

        else:

            breach_status = (
                f"Found in {breach_count:,} known breaches."
            )


        pdf_file = create_pdf_report(
            result,
            hashed_password,
            breach_status
        )

        with open(pdf_file, "rb") as file:

            st.download_button(
                label="📥 Download Security Report",
                data=file,
                file_name="Password_Security_Report.pdf",
                mime="application/pdf"
            )


        # ---------------- STRONG PASSWORD GENERATOR ----------------

        st.subheader("🔑 Suggested Strong Password")

        suggested_password = generate_password(16)

        st.code(suggested_password)

        st.info(
            "💡 This is a randomly generated password suggestion."
        )