import openai
import google.generativeai as genai
from typing import List, Dict

class AIService:
    def __init__(self, config):
        self.openai_api_key = config.get('OPENAI_API_KEY')
        self.gemini_api_key = config.get('GEMINI_API_KEY')
        
        if self.openai_api_key:
            openai.api_key = self.openai_api_key
        
        if self.gemini_api_key:
            genai.configure(api_key=self.gemini_api_key)
    
    def generate_response(self, message: str, history: List[Dict], 
                         knowledge: List[Dict], model: str = 'openai') -> str:
        """Generate AI response using selected model"""
        
        # Build context
        context = self._build_context(history, knowledge)
        full_prompt = f"{context}\n\nUser Question: {message}"
        
        if model == 'openai':
            return self._openai_response(full_prompt)
        elif model == 'gemini':
            return self._gemini_response(full_prompt)
        else:
            raise ValueError(f"Unknown model: {model}")
    
    def _build_context(self, history: List[Dict], knowledge: List[Dict]) -> str:
        """Build context from history and knowledge base"""
        context = "You are an academic AI assistant. Help students with their questions.\n\n"
        
        if knowledge:
            context += "Knowledge Base:\n"
            for item in knowledge[-5:]:
                context += f"- {item.get('topic')}: {item.get('content')}\n"
            context += "\n"
        
        if history:
            context += "Recent Conversation:\n"
            for msg in history[-5:]:
                role = msg.get('role', 'unknown')
                content = msg.get('content', '')
                context += f"{role.capitalize()}: {content}\n"
        
        return context
    
    def _openai_response(self, prompt: str) -> str:
        try:
            response = openai.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a helpful academic assistant."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500,
                temperature=0.7
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"OpenAI Error: {str(e)}"
    
    def _gemini_response(self, prompt: str) -> str:
        try:
            model = genai.GenerativeModel('gemini-2.5-flash')
            response = model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Gemini Error: {str(e)}"
