import streamlit as st
import requests
import json
import os
import streamlit.components.v1 as components

# Configure page
st.set_page_config(layout="wide", page_title="Text-to-CAD Generator")

st.title("Text-to-CAD Generator")
st.markdown("Convert natural language descriptions into engineering designs (DXF/BIM).")

# Sidebar
st.sidebar.header("Controls")
api_url = st.sidebar.text_input("Backend API URL", "http://localhost:8000")

# Input
prompt = st.text_area("Describe your design:", 
                      placeholder="Example: 15m steel pipeline with 2 ball valves and a 5m tall storage tank",
                      height=100)

if st.button("Generate Design", type="primary"):
    if not prompt.strip():
        st.warning("Please enter a design description!")
    else:
        with st.spinner("🤖 Processing with Gemini AI..."):
            try:
                st.info(f"📤 Sending prompt: {prompt}")
                
                # Call Backend
                response = requests.post(f"{api_url}/generate", params={"prompt": prompt}, timeout=30)
                
                if response.status_code == 200:
                    design_data = response.json()
                    st.session_state['design_data'] = design_data
                    st.session_state['last_prompt'] = prompt
                    st.success(f"✅ Design generated with {len(design_data['components'])} components!")
                    st.rerun()
                else:
                    st.error(f"❌ Error: {response.status_code} - {response.text}")
            except requests.exceptions.Timeout:
                st.error("⏱️ Request timeout. The AI is taking too long to respond.")
            except requests.exceptions.ConnectionError:
                st.error("🔌 Connection Error: Make sure the backend is running at " + api_url)
            except Exception as e:
                st.error(f"❌ Unexpected Error: {e}")

# Visualization Section
if 'design_data' in st.session_state:
    st.header("3D Preview")
    
    # Load template
    template_path = os.path.join(os.path.dirname(__file__), "viewer_template.html")
    with open(template_path, "r") as f:
        html_template = f.read()
    
    # Inject data
    design_json = json.dumps(st.session_state['design_data'])
    html_content = html_template.replace("__DESIGN_DATA__", design_json)
    
    # Render
    components.html(html_content, height=600)

    # Download Section
    st.header("Downloads")
    col1, col2 = st.columns(2)
    
    # Simple way to trigger download of DXF from backend
    # We can use st.markdown link or button that calls API
    
    dxf_url = f"{api_url}/download/dxf?prompt={requests.utils.quote(prompt)}"
    col1.markdown(f"[Download DXF]({dxf_url})")
    
    # Mock IFC button
    col2.button("Download IFC (Coming Soon)", disabled=True)

# Debug view of JSON
if 'design_data' in st.session_state:
    with st.expander("View Raw JSON"):
        st.json(st.session_state['design_data'])
