# app_streamlit.py
import streamlit as st
from file_processor import FileProcessor
from ai_mentor import AIMentor
from visualizer import Visualizer
import base64
from io import BytesIO

# Initialize components
file_processor = FileProcessor()
ai_mentor = AIMentor()
visualizer = Visualizer()

st.title("Mentor AI Chatbot")

# File upload
uploaded_file = st.file_uploader("Upload your study materials", 
                                type=['txt', 'pdf', 'docx', 'jpg', 'jpeg', 'png'])

if uploaded_file is not None:
    # Save uploaded file
    with open(f"temp_{uploaded_file.name}", "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    # Extract text
    try:
        text = file_processor.extract_text(f"temp_{uploaded_file.name}")
        st.success("File processed successfully!")
        
        # Process with AI
        with st.spinner("Analyzing your materials..."):
            processed_data = ai_mentor.process_material(text)
        
        # Display summary
        st.subheader("Summary")
        st.write(processed_data['summary'])
        
        # Display key concepts
        st.subheader("Key Concepts")
        st.write(", ".join(processed_data['key_concepts']))
        
        # Display visualizations
        st.subheader("Visualizations")
        col1, col2 = st.columns(2)
        
        with col1:
            st.image(base64.b64decode(visualizer.concept_map(processed_data['key_concepts'])), 
                    caption="Concept Map", use_column_width=True)
        
        with col2:
            st.image(base64.b64decode(visualizer.word_cloud(text)), 
                    caption="Word Cloud", use_column_width=True)
        
        # Chat interface
        st.subheader("Chat with Your AI Mentor")
        
        if "messages" not in st.session_state:
            st.session_state.messages = []
        
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
        
        if prompt := st.chat_input("Ask a question about your materials..."):
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)
            
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    # Simple intent recognition
                    if any(word in prompt.lower() for word in ['explain', 'what is', 'tell me about']):
                        concepts = ai_mentor.identify_concepts(prompt)
                        if concepts:
                            response = ai_mentor.generate_explanation(concepts[0])
                        else:
                            response = "I'm not sure what concept you want me to explain. Could you be more specific?"
                    else:
                        response = ai_mentor.answer_question(prompt, text)
                
                st.markdown(response)
                st.session_state.messages.append({"role": "assistant", "content": response})
    
    except Exception as e:
        st.error(f"Error processing file: {str(e)}")