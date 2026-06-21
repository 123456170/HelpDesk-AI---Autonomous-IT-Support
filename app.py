import streamlit as st
import pandas as pd
from datetime import datetime

# Simulated Known Issues Database
KNOWN_ISSUES = {
    "password reset": {"action": "Send OTP and guide to self-service portal", "resolution": "User can reset via portal"},
    "account locked": {"action": "Verify identity and unlock via AD", "resolution": "Account unlocked"},
    "vpn not connecting": {"action": "Check client version, config, and provide fix steps", "resolution": "VPN connected"},
    "outlook not loading": {"action": "Clear profile cache and repair Office", "resolution": "Outlook working"},
    "slow computer": {"action": "Run diagnostic script and recommend actions", "resolution": "Performance improved"}
}

st.title("🛠️ HelpDesk AI - Autonomous IT Support")
st.markdown("24/7 Enterprise Technical Support Agent")

# User Input
user_name = st.text_input("Your Name", "")
user_email = st.text_input("Your Email", "")
ticket_description = st.text_area("Describe your issue", "e.g., I can't reset my password or my VPN is not connecting", height=150)

if st.button("Submit Ticket"):
    if not ticket_description.strip():
        st.error("Please describe your issue.")
    else:
        # STEP 1: CLASSIFY
        desc_lower = ticket_description.lower()
        if any(word in desc_lower for word in ["laptop", "monitor", "keyboard", "printer"]):
            category = "Hardware"
        elif any(word in desc_lower for word in ["install", "license", "crash", "outlook", "slow"]):
            category = "Software"
        elif any(word in desc_lower for word in ["password", "vpn", "permissions", "locked", "account"]):
            category = "Access"
        elif any(word in desc_lower for word in ["wifi", "connectivity", "speed", "voip"]):
            category = "Network"
        else:
            category = "Other"
        
        priority = "P1" if any(x in desc_lower for x in ["urgent", "down", "can't work"]) else "P2" if "slow" in desc_lower else "P3"
        
        st.success(f"**Ticket Classified** → **{category}** | Priority: **{priority}**")
        
        # STEP 2: AUTO-RESOLVE
        resolved = False
        for issue, info in KNOWN_ISSUES.items():
            if issue in desc_lower:
                st.info(f"🔧 **Auto-resolving**: {issue.upper()}")
                st.write(info["action"])
                st.success(f"✅ **Resolution**: {info['resolution']}")
                resolved = True
                break
        
        if not resolved:
            st.warning("🤖 No exact match found. Trying general troubleshooting...")
            st.write("• Restart your device\n• Check cables/internet\n• Update your apps")
            st.info("If the issue continues, it will be escalated automatically.")
        
        # Ticket Logging
        ticket_id = f"TKT-{datetime.now().strftime('%Y%m%d%H%M%S')}"
        new_ticket = pd.DataFrame([{
            "Ticket_ID": ticket_id,
            "User": user_name or "Anonymous",
            "Email": user_email,
            "Category": category,
            "Priority": priority,
            "Description": ticket_description,
            "Status": "Processed",
            "Timestamp": datetime.now()
        }])
        
        if "tickets" not in st.session_state:
            st.session_state.tickets = new_ticket
        else:
            st.session_state.tickets = pd.concat([st.session_state.tickets, new_ticket], ignore_index=True)
        
        st.subheader("Your Ticket Details")
        st.dataframe(st.session_state.tickets.tail(1), use_container_width=True)
        st.success(f"✅ **Ticket {ticket_id}** has been created and processed!")

# Sidebar Knowledge Base
st.sidebar.header("📚 Quick Fixes")
for issue, info in KNOWN_ISSUES.items():
    st.sidebar.write(f"**{issue.title()}** → {info['action']}")

st.sidebar.markdown("---")
st.sidebar.info("SLA Targets:\nP1=1hr | P2=4hr | P3=24hr | P4=72hr")