import streamlit as st
import requests
import pandas as pd
import json
from pathlib import Path

API_URL = "http://localhost:8000"

st.set_page_config(page_title="GRC Dashboard", layout="wide")

st.title("Blockchain-Augmented GRC Dashboard")
st.markdown("Real-time compliance monitoring with blockchain-based evidence integrity")

# Sidebar for navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio("Select Page", ["Dashboard", "Evidence", "Compliance", "Blockchain", "Risk"])

if page == "Dashboard":
    st.header("Overview")
    
    # Fetch metrics
    try:
        compliance_response = requests.get(f"{API_URL}/api/compliance/evaluate")
        blockchain_response = requests.get(f"{API_URL}/api/blockchain/chain")
        risk_response = requests.get(f"{API_URL}/api/risk/calculate")
        
        if compliance_response.status_code == 200:
            compliance_data = compliance_response.json()
            compliance_score = compliance_data.get("compliance_score", 0)
        else:
            compliance_score = 0
        
        if blockchain_response.status_code == 200:
            blockchain_data = blockchain_response.json()
            chain_length = blockchain_data.get("length", 0)
            chain_valid = requests.get(f"{API_URL}/api/blockchain/verify").json().get("valid", False)
        else:
            chain_length = 0
            chain_valid = False
        
        if risk_response.status_code == 200:
            risk_data = risk_response.json()
            total_risk = risk_data.get("total_risk", 0)
        else:
            total_risk = 0
        
        # Display metrics
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Compliance Score", f"{compliance_score:.1f}%")
        with col2:
            st.metric("Evidence Integrity", "Valid" if chain_valid else "Invalid")
        with col3:
            st.metric("Total Risk (ALE)", f"${total_risk:,.2f}")
        with col4:
            st.metric("Blockchain Blocks", chain_length)
        
        # Action buttons
        st.subheader("Actions")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Collect New Evidence"):
                response = requests.post(f"{API_URL}/api/evidence/collect", json={"collector_id": "Agent1"})
                if response.status_code == 200:
                    st.success("Evidence collected successfully!")
                    st.rerun()
                else:
                    st.error("Failed to collect evidence")
        
        with col2:
            if st.button("Verify Blockchain"):
                response = requests.get(f"{API_URL}/api/blockchain/verify")
                if response.status_code == 200:
                    valid = response.json().get("valid", False)
                    if valid:
                        st.success("Blockchain integrity verified!")
                    else:
                        st.error("Blockchain integrity check failed!")
    
    except Exception as e:
        st.error(f"Error connecting to API: {str(e)}")
        st.info("Make sure the FastAPI server is running on http://localhost:8000")

elif page == "Evidence":
    st.header("Evidence Records")
    
    try:
        response = requests.get(f"{API_URL}/api/evidence/list")
        if response.status_code == 200:
            evidence_files = response.json().get("evidence_files", [])
            
            if evidence_files:
                st.write(f"Total evidence files: {len(evidence_files)}")
                
                # Display as table
                df = pd.DataFrame(evidence_files, columns=["Evidence File"])
                st.table(df)
                
                # Collect new evidence
                st.subheader("Collect New Evidence")
                collector_id = st.text_input("Collector ID", "Agent1")
                if st.button("Collect Evidence"):
                    response = requests.post(f"{API_URL}/api/evidence/collect", json={"collector_id": collector_id})
                    if response.status_code == 200:
                        st.success("Evidence collected successfully!")
                        st.json(response.json())
                        st.rerun()
                    else:
                        st.error("Failed to collect evidence")
            else:
                st.info("No evidence files found. Collect your first evidence!")
                if st.button("Collect First Evidence"):
                    response = requests.post(f"{API_URL}/api/evidence/collect", json={"collector_id": "Agent1"})
                    if response.status_code == 200:
                        st.success("Evidence collected successfully!")
                        st.rerun()
        else:
            st.error("Failed to fetch evidence list")
    
    except Exception as e:
        st.error(f"Error: {str(e)}")

elif page == "Compliance":
    st.header("Compliance Evaluation")
    
    try:
        response = requests.get(f"{API_URL}/api/compliance/evaluate")
        if response.status_code == 200:
            data = response.json()
            
            # Overall score
            st.subheader("Overall Compliance")
            score = data.get("compliance_score", 0)
            st.progress(score / 100)
            st.write(f"Compliance Score: {score:.1f}%")
            st.write(f"Satisfied Controls: {data.get('satisfied_controls', 0)} / {data.get('total_controls', 0)}")
            
            # Detailed results
            st.subheader("Control Details")
            results = data.get("results", [])
            
            if results:
                df = pd.DataFrame(results)
                df["Status"] = df["status"].apply(lambda x: "✅" if x == "Compliant" else "❌")
                st.table(df[["control", "Status", "standard", "actual_value"]])
            
            # Show rules
            with st.expander("View Compliance Rules"):
                rules_response = requests.get(f"{API_URL}/api/compliance/rules")
                if rules_response.status_code == 200:
                    st.json(rules_response.json())
        else:
            st.error("Failed to evaluate compliance")
    
    except Exception as e:
        st.error(f"Error: {str(e)}")

elif page == "Blockchain":
    st.header("Blockchain Ledger")
    
    try:
        # Verify chain
        verify_response = requests.get(f"{API_URL}/api/blockchain/verify")
        if verify_response.status_code == 200:
            valid = verify_response.json().get("valid", False)
            if valid:
                st.success("✅ Blockchain integrity verified")
            else:
                st.error("❌ Blockchain integrity check failed")
        
        # Get chain
        chain_response = requests.get(f"{API_URL}/api/blockchain/chain")
        if chain_response.status_code == 200:
            chain_data = chain_response.json()
            chain = chain_data.get("chain", [])
            
            st.write(f"Total blocks: {len(chain)}")
            
            if chain:
                # Display blocks
                for block in chain:
                    with st.expander(f"Block #{block['block_number']}"):
                        st.json(block)
            else:
                st.info("No blocks in blockchain yet. Collect evidence to create blocks.")
    
    except Exception as e:
        st.error(f"Error: {str(e)}")

elif page == "Risk":
    st.header("Risk Assessment")
    
    try:
        response = requests.get(f"{API_URL}/api/risk/calculate")
        if response.status_code == 200:
            data = response.json()
            
            # Total risk
            total_risk = data.get("total_risk", 0)
            st.subheader(f"Total Annual Loss Expectancy (ALE): ${total_risk:,.2f}")
            
            # Risk breakdown
            risks = data.get("risks", [])
            
            if risks:
                st.subheader("Risk by Control")
                df = pd.DataFrame(risks)
                
                # Create bar chart
                st.bar_chart(df.set_index("control")["risk_value"])
                
                # Detailed table
                st.table(df)
            else:
                st.info("No risks detected. All controls are compliant!")
            
            # Show risk parameters
            with st.expander("View Risk Parameters"):
                params_response = requests.get(f"{API_URL}/api/risk/parameters")
                if params_response.status_code == 200:
                    st.json(params_response.json())
        else:
            st.error("Failed to calculate risk")
    
    except Exception as e:
        st.error(f"Error: {str(e)}")

# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("### About")
st.sidebar.markdown("This dashboard provides real-time monitoring of compliance, risk, and evidence integrity using blockchain technology.")
