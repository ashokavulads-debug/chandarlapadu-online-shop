import streamlit as st

# --- Page config ---
st.set_page_config(page_title="Chandarlapadu Shop", layout="wide")

# --- Title ---
st.title("🌟 Welcome to My Internet Shop - Chandarlapadu")

# --- Shop Info ---
st.subheader("Our Services")
st.write("""
- Printing & Scanning  
- Photocopying  
- Internet Access & Online Payments  
- Mobile Recharge & Bill Payments  
- Courier Services  
""")

# --- Google Map ---
st.subheader("Find Us Here")
st.markdown(
    """
<iframe 
  src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3847.123456789!2d80.543210!3d16.123456!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x3a4c1234567890ab%3A0xc123456789abcdef!2sChandarlapadu%2C+Andhra+Pradesh%2C+India!5e0!3m2!1sen!2sin!4v1690000000000!5m2!1sen!2sin" 
  width="100%" height="450" style="border:0;" allowfullscreen="" loading="lazy">
</iframe>
""", unsafe_allow_html=True
)

# --- Contact Info ---
st.subheader("Contact Us")
st.write("📞 Phone: +91-XXXXXXXXXX")
st.write("📧 Email: yourshopemail@example.com")
st.write("🌐 Visit our website: [Your Website](http://yourwebsite.com)")
