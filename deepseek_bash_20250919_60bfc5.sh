# Create a new directory for your project
mkdir mentor-ai-chatbot
cd mentor-ai-chatbot

# Set up a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install necessary packages
pip install transformers torch flask python-dotenv pdf2image pytesseract pdfplumber
pip install matplotlib plotly streamlit  # For visualization and UI