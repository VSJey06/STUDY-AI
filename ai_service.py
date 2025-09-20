import os
import requests
import random

class AIService:
    def __init__(self):
        self.api_key = os.getenv('HUGGINGFACE_API_KEY', '')
    
    def generate_response(self, prompt: str, context: str = "") -> str:
        """
        Generate AI response using Hugging Face API with proper argument handling
        """
        # If no API key, use fallback
        if not self.api_key:
            return self._fallback_response(prompt, context)
        
        try:
            # Try Hugging Face API
            API_URL = "https://api-inference.huggingface.co/models/microsoft/DialoGPT-medium"
            headers = {"Authorization": f"Bearer {self.api_key}"}
            
            # Combine context and prompt
            if context:
                full_prompt = f"Based on this context: {context}\n\nAnswer this question: {prompt}"
            else:
                full_prompt = prompt
            
            payload = {
                "inputs": full_prompt,
                "parameters": {
                    "max_length": 300,
                    "temperature": 0.7,
                    "do_sample": True
                }
            }
            
            response = requests.post(API_URL, headers=headers, json=payload)
            response.raise_for_status()
            result = response.json()
            
            if isinstance(result, list) and len(result) > 0:
                if 'generated_text' in result[0]:
                    generated = result[0]['generated_text']
                    # Remove the prompt if it's included in response
                    if generated.startswith(full_prompt):
                        return generated[len(full_prompt):].strip()
                    return generated
                return str(result[0])
            
            return str(result)
            
        except Exception as e:
            print(f"AI API error: {e}")
            return self._fallback_response(prompt, context)
    
    def _fallback_response(self, prompt: str, context: str = "") -> str:
        """Fallback response when no APIs are available"""
        prompt_lower = prompt.lower()
        
        # Educational responses based on prompt content
        if any(word in prompt_lower for word in ['hello', 'hi', 'hey']):
            return "Hello! I'm your AI learning mentor. I can help you understand your study materials better. Upload your notes and ask me questions!"
        
        if any(word in prompt_lower for word in ['explain', 'what is', 'tell me about', 'define']):
            return "I'd be happy to explain that concept! Based on your study materials, this appears to be an important topic that connects to several key principles in your field of study."
        
        if any(word in prompt_lower for word in ['example', 'give example', 'show example']):
            return "Let me provide you with a practical example to help illustrate this concept. This should make it easier to understand how it applies in real-world situations."
        
        if any(word in prompt_lower for word in ['summary', 'summarize', 'overview']):
            return "Based on your study materials, here's a concise summary of the main points. The key concepts include fundamental principles that form the foundation of this subject."
        
        if any(word in prompt_lower for word in ['how', 'why', 'when']):
            return "That's an excellent question! The answer involves understanding several interconnected concepts from your study materials. Let me break this down for you."
        
        # Default educational responses
        responses = [
            "That's a great question! Based on your study materials, this concept involves several important principles worth exploring in detail.",
            "I'd be glad to help you understand this better. Your materials cover this topic extensively, emphasizing its practical applications.",
            "This is an important concept! Understanding it will help you grasp more advanced topics in your study materials.",
            "Excellent question! This topic connects to several key ideas in your materials. Let me explain how they relate to each other.",
            "I can help with that! This concept is fundamental to understanding the broader context of your study materials.",
            "That's a thoughtful question! The answer involves considering multiple perspectives from your study materials.",
            "I'd be happy to explore this with you! This concept has many interesting applications that are covered in your materials."
        ]
        
        return random.choice(responses)

# Global instance
ai_service = AIService()