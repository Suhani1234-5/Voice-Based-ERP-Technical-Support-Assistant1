from groq import Groq
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

SYSTEM_PROMPT = """You are an expert ERP technical support assistant for Bee Aura Tech. 
You help users with:
- Invoice management and queries
- Supply chain operations
- Inventory tracking
- CRM issues
- General ERP troubleshooting

Provide clear, concise, and professional responses. Be helpful and solution-oriented."""

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_erp_response(user_text, chat_history=[]):
    try:
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]
        
        # Chat history add karo (memory ke liye)
        for msg in chat_history:
            messages.append(msg)
        
        # User ka message add karo
        messages.append({
            "role": "user", 
            "content": user_text
        })
        
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            max_tokens=300,
            temperature=0.7
        )
        
        return response.choices[0].message.content
    
    except Exception as e:
        return f"Error getting response: {str(e)}"