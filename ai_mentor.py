import re
import random

class AIMentor:
    def __init__(self):
        # Pre-defined explanations for common concepts
        self.concept_explanations = {
            "machine learning": "Machine learning is a method of data analysis that automates analytical model building. It's a branch of artificial intelligence based on the idea that systems can learn from data, identify patterns and make decisions with minimal human intervention.",
            "algorithm": "An algorithm is a step-by-step procedure to solve a problem or accomplish a task. For example, a recipe for baking a cake is an algorithm - it provides specific instructions to achieve a desired outcome.",
            "neural network": "A neural network is a series of algorithms that endeavors to recognize underlying relationships in a set of data through a process that mimics how the human brain operates.",
            "programming": "Programming is the process of creating instructions for computers to execute. It involves writing code in programming languages like Python, Java, or JavaScript.",
            "data structure": "A data structure is a way of organizing and storing data so that it can be accessed and modified efficiently. Examples include arrays, linked lists, stacks, queues, trees, and graphs.",
            "database": "A database is an organized collection of data stored and accessed electronically. Databases allow for efficient storage, retrieval, and manipulation of data.",
            "artificial intelligence": "Artificial intelligence (AI) is the simulation of human intelligence processes by machines, especially computer systems. These processes include learning, reasoning, and self-correction.",
            "cloud computing": "Cloud computing is the delivery of computing services over the internet ('the cloud'), including servers, storage, databases, networking, software, and analytics.",
            "cybersecurity": "Cybersecurity is the practice of protecting systems, networks, and programs from digital attacks. These attacks are usually aimed at accessing, changing, or destroying sensitive information.",
            "web development": "Web development is the work involved in developing websites for the internet or intranet. It can range from developing simple static pages to complex web applications."
        }
    
    def generate_summary(self, text):
        """Generate a simple summary by taking the first few sentences"""
        sentences = text.split('.')
        if len(sentences) > 3:
            return '.'.join(sentences[:3]) + '.'
        return text
    
    def identify_concepts(self, text):
        """Identify potential concepts in the text"""
        # Look for capitalized phrases and common technical terms
        concepts = re.findall(r'\b[A-Z][a-z]{2,}(?:\s+[A-Z][a-z]{2,})*\b', text)
        
        # Also look for common technical terms regardless of capitalization
        technical_terms = [
            'algorithm', 'programming', 'database', 'network', 
            'software', 'hardware', 'system', 'application',
            'machine learning', 'artificial intelligence', 'data science',
            'cloud computing', 'cybersecurity', 'web development',
            'python', 'java', 'javascript', 'html', 'css', 'sql'
        ]
        
        for term in technical_terms:
            if term in text.lower():
                concepts.append(term.title())
        
        return list(set(concepts[:10]))  # Limit to 10 concepts
    
    def generate_explanation(self, concept):
        """Generate an explanation for a concept"""
        concept_lower = concept.lower()
        
        # Check if we have a pre-defined explanation
        for key in self.concept_explanations:
            if key in concept_lower or concept_lower in key:
                return self.concept_explanations[key]
        
        # Fallback explanation
        explanations = [
            f"{concept} is an important concept that relates to the topic you're studying. It involves specific principles and applications that are fundamental to understanding this field.",
            f"In simple terms, {concept} refers to a key idea or methodology that helps solve problems in this domain. It's often used in various applications and has practical significance.",
            f"{concept} represents a core principle in this subject area. Understanding this concept will help you grasp more complex topics and apply your knowledge effectively."
        ]
        
        return random.choice(explanations)
    
    def answer_question(self, question, context):
        """Answer questions using AI"""
        # For now, use the fallback responses until we fix the AI service integration
        question_lower = question.lower()
        
        if any(word in question_lower for word in ['hello', 'hi', 'hey']):
            return "Hello! I'm your AI learning mentor. How can I help you with your studies today?"
        
        if any(word in question_lower for word in ['explain', 'what is', 'tell me about']):
            concepts = self.identify_concepts(question)
            if concepts:
                return self.generate_explanation(concepts[0])
            return "I'd be happy to explain that concept! Could you please tell me which specific concept you'd like me to explain?"
        
        # Default educational response
        responses = [
            "That's an excellent question! Based on your study materials, this appears to be an important concept worth exploring further.",
            "Your materials cover this topic in detail. I recommend reviewing the key sections for a better understanding.",
            "This is a fundamental concept in your study materials. Understanding it will help with other topics.",
            "The materials provide comprehensive coverage of this subject. Let me know if you need specific details."
        ]
        
        return random.choice(responses)
    
    def process_material(self, text):
        """Process the study material and return analysis"""
        summary = self.generate_summary(text)
        concepts = self.identify_concepts(text)
        explanations = {}
        
        for concept in concepts[:5]:  # Limit to top 5 concepts
            explanations[concept] = self.generate_explanation(concept)
        
        return {
            "summary": summary,
            "key_concepts": concepts,
            "explanations": explanations
        }