from flask import Flask, request, jsonify, render_template
from file_processor import FileProcessor
from ai_mentor import AIMentor
from visualizer import Visualizer
from ai_service import ai_service
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Initialize components
file_processor = FileProcessor()
ai_mentor = AIMentor()
visualizer = Visualizer()

def create_template_if_missing():
    """Create the templates directory and index.html if they don't exist"""
    templates_dir = 'templates'
    if not os.path.exists(templates_dir):
        os.makedirs(templates_dir)
        print(f"Created {templates_dir} directory")
    
    index_path = os.path.join(templates_dir, 'index.html')
    if not os.path.exists(index_path):
        # Create a basic index.html file
        basic_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mentor AI Chatbot</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }
        .container { max-width: 800px; margin: 0 auto; background: white; padding: 20px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
        h1 { color: #2c3e50; }
        .upload-section { background: #f0f8ff; padding: 20px; border-radius: 8px; margin-bottom: 20px; }
        button { padding: 10px 20px; background: #4CAF50; color: white; border: none; border-radius: 4px; cursor: pointer; }
        button:hover { background: #45a049; }
        #results { display: none; margin-top: 20px; }
        .status-error { color: red; background: #ffe6e6; padding: 10px; border-radius: 5px; }
        .status-success { color: green; background: #e6ffe6; padding: 10px; border-radius: 5px; }
        .status-info { color: blue; background: #e6f0ff; padding: 10px; border-radius: 5px; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Mentor AI Chatbot</h1>
        
        <div class="upload-section">
            <h2>Upload Your Study Materials</h2>
            <p>Supported formats: .txt, .pdf files</p>
            <input type="file" id="file-input" accept=".txt,.pdf">
            <button onclick="uploadFile()">Upload and Process</button>
            <div id="upload-status"></div>
        </div>
        
        <div id="results">
            <h2>Analysis Results</h2>
            <div id="summary"></div>
            <h3>Key Concepts</h3>
            <ul id="concepts-list"></ul>
            
            <div style="margin-top: 20px; padding: 15px; border: 1px solid #ddd; border-radius: 8px;">
                <h2>Chat with Your AI Mentor</h2>
                <div id="chat-messages" style="height: 200px; overflow-y: auto; border: 1px solid #eee; padding: 10px; margin-bottom: 10px;"></div>
                <input type="text" id="message-input" placeholder="Ask something..." style="width: 70%; padding: 8px;">
                <button onclick="sendMessage()">Send</button>
            </div>
        </div>
    </div>

    <script>
        let context = '';
        
        async function uploadFile() {
            const fileInput = document.getElementById('file-input');
            const file = fileInput.files[0];
            const statusDiv = document.getElementById('upload-status');
            
            if (!file) {
                showStatus('Please select a file first.', 'error');
                return;
            }
            
            showStatus('Uploading and processing your file...', 'info');
            
            const formData = new FormData();
            formData.append('file', file);
            
            try {
                const response = await fetch('/upload', {
                    method: 'POST',
                    body: formData
                });
                
                const data = await response.json();
                
                if (data.error) {
                    showStatus('Error: ' + data.error, 'error');
                    return;
                }
                
                document.getElementById('summary').textContent = data.summary;
                
                const conceptsList = document.getElementById('concepts-list');
                conceptsList.innerHTML = '';
                data.key_concepts.forEach(concept => {
                    const li = document.createElement('li');
                    li.textContent = concept;
                    conceptsList.appendChild(li);
                });
                
                document.getElementById('results').style.display = 'block';
                showStatus('File processed successfully!', 'success');
                
                // Store context for chat
                context = JSON.stringify(data);
                
            } catch (error) {
                showStatus('Upload failed: ' + error.message, 'error');
            }
        }
        
        async function sendMessage() {
            const input = document.getElementById('message-input');
            const message = input.value.trim();
            if (!message) return;
            
            const chatDiv = document.getElementById('chat-messages');
            chatDiv.innerHTML += '<div><strong>You:</strong> ' + message + '</div>';
            input.value = '';
            
            try {
                const response = await fetch('/chat', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ message: message, context: context })
                });
                const data = await response.json();
                chatDiv.innerHTML += '<div><strong>AI:</strong> ' + data.response + '</div>';
                chatDiv.scrollTop = chatDiv.scrollHeight;
            } catch (error) {
                chatDiv.innerHTML += '<div><strong>AI:</strong> Error processing request</div>';
            }
        }
        
        function showStatus(message, type) {
            const statusDiv = document.getElementById('upload-status');
            statusDiv.innerHTML = message;
            statusDiv.className = 'status-' + type;
        }
        
        // Allow sending message with Enter key
        document.getElementById('message-input').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                sendMessage();
            }
        });
    </script>
</body>
</html>"""
        
        with open(index_path, 'w', encoding='utf-8') as f:
            f.write(basic_html)
        print(f"Created {index_path} file")
        
    return index_path

@app.route('/')
def index():
    try:
        return render_template('index.html')
    except:
        create_template_if_missing()
        return """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Mentor AI Chatbot</title>
            <style>
                body { font-family: Arial, sans-serif; margin: 40px; }
                h1 { color: #2c3e50; }
            </style>
        </head>
        <body>
            <h1>Mentor AI Chatbot</h1>
            <p>Template created successfully! Please refresh the page.</p>
            <p>If you still see this message, check that the 'templates' folder exists with 'index.html' inside it.</p>
            <a href="/">Refresh Page</a>
        </body>
        </html>
        """

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    # Check file extension
    if not any(file.filename.lower().endswith(ext) for ext in ['.txt', '.pdf']):
        return jsonify({'error': 'Unsupported file type. Please upload .txt or .pdf files.'}), 400
    
    # Create uploads directory if it doesn't exist
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    file_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(file_path)
    
    try:
        # Extract text from the file
        text = file_processor.extract_text(file_path)
        
        # Check if text extraction failed
        if "error" in text.lower() or "could not" in text.lower() or "unsupported" in text.lower():
            # Clean up the file
            if os.path.exists(file_path):
                os.remove(file_path)
            return jsonify({'error': text}), 400
        
        # Process the material with AI
        processed_data = ai_mentor.process_material(text)
        
        # Generate visualizations
        concept_map = visualizer.concept_map(processed_data['key_concepts'])
        word_cloud = visualizer.word_cloud(text)
        knowledge_graph = visualizer.knowledge_graph(processed_data['key_concepts'])
        
        # Return results
        return jsonify({
            'success': True,
            'summary': processed_data['summary'],
            'key_concepts': processed_data['key_concepts'],
            'explanations': processed_data['explanations'],
            'visualizations': {
                'concept_map': concept_map,
                'word_cloud': word_cloud,
                'knowledge_graph': knowledge_graph
            }
        })
    
    except Exception as e:
        # Clean up the file if there was an error
        if os.path.exists(file_path):
            os.remove(file_path)
        return jsonify({'error': f"Server error: {str(e)}"}), 500

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.json
        message = data.get('message', '')
        context = data.get('context', '')
        
        if not message.strip():
            return jsonify({'response': 'Please enter a message.'})
        
        # Use AI service to generate response with correct arguments
        response = ai_service.generate_response(message, context)
        return jsonify({'response': response})
    
    except Exception as e:
        return jsonify({'response': f"I encountered an error: {str(e)}"})

@app.errorhandler(413)
def too_large(e):
    return jsonify({'error': 'File too large. Maximum size is 16MB.'}), 413

if __name__ == '__main__':
    # Create necessary directories
    os.makedirs('uploads', exist_ok=True)
    create_template_if_missing()
    
    print("Starting Mentor AI Chatbot with Generative AI...")
    print("Open http://localhost:5000 in your browser")
    app.run(debug=True, host='0.0.0.0', port=5000)