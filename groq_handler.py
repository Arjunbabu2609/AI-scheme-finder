import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

class GroqHandler:
    """Handler for Groq API interactions"""
    
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError("GROQ_API_KEY not found in environment variables")
        
        self.client = Groq(api_key=self.api_key)
        self.model = "mixtral-8x7b-32768"  # Or use "llama-2-70b-chat"
    
    def analyze_eligibility(self, user_profile: dict, scheme: dict) -> dict:
        """
        Analyze if user is eligible for a scheme using Groq
        
        Args:
            user_profile: User's details (age, income, caste, education, etc.)
            scheme: Scheme details with eligibility criteria
        
        Returns:
            Analysis with eligibility status and reasons
        """
        prompt = f"""
        Analyze if this person is eligible for the following government scheme.
        
        User Profile:
        {self._format_dict(user_profile)}
        
        Scheme Requirements:
        {self._format_dict(scheme)}
        
        Provide:
        1. Eligible (Yes/No)
        2. Matching criteria
        3. Reasons for ineligibility (if any)
        4. Next steps
        
        Keep response concise and factual.
        """
        
        return self._call_groq(prompt)
    
    def generate_scheme_summary(self, scheme: dict) -> str:
        """Generate a concise summary of a scheme"""
        prompt = f"""
        Create a 2-sentence summary of this government scheme:
        
        {self._format_dict(scheme)}
        
        Make it easy to understand for a general audience.
        """
        
        return self._call_groq(prompt)
    
    def extract_key_info(self, scheme_text: str) -> dict:
        """Extract structured data from scheme description"""
        prompt = f"""
        Extract the following from this government scheme description:
        1. Scheme name
        2. Main eligibility criteria (list)
        3. Required documents (list)
        4. Key benefits
        5. Application process
        
        Scheme Text:
        {scheme_text}
        
        Return as structured format.
        """
        
        return self._call_groq(prompt)
    
    def find_matching_schemes(self, user_profile: dict, schemes: list) -> list:
        """Find schemes matching user profile"""
        prompt = f"""
        From these {len(schemes)} government schemes, identify which ones this person is likely eligible for:
        
        User Profile:
        {self._format_dict(user_profile)}
        
        Schemes:
        {self._format_list(schemes)}
        
        Return only scheme names that match.
        """
        
        return self._call_groq(prompt)
    
    def answer_query(self, query: str, schemes: list) -> str:
        """Answer user queries about schemes using Groq"""
        prompt = f"""
        Answer this question about Indian government schemes:
        
        Question: {query}
        
        Reference Data:
        {self._format_list(schemes[:5])}
        
        Provide accurate, helpful information based on official government schemes.
        """
        
        return self._call_groq(prompt)
    
    def _call_groq(self, prompt: str) -> str:
        """Internal method to call Groq API"""
        try:
            message = self.client.messages.create(
                model=self.model,
                max_tokens=1024,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )
            return message.content[0].text
        except Exception as e:
            return f"Error calling Groq API: {str(e)}"
    
    def _format_dict(self, data: dict) -> str:
        """Format dictionary for prompt"""
        return "\n".join([f"- {k}: {v}" for k, v in data.items()])
    
    def _format_list(self, data: list) -> str:
        """Format list for prompt"""
        return "\n".join([f"{i+1}. {item}" for i, item in enumerate(data)])