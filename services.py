from google import genai

class AIservice:
    def __init__(self):
        self.Client = genai.Client()
    
    def generate_reply(self, prompt):
        response = self.Client.models.generate_content(model = "gemini-3.5-flash-lite",contents = prompt)
        return response.text 
        
    
