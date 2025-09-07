from openai import OpenAI
import json
from pypdf import PdfReader

# Import from our organized modules
from src import config
from src.tools import schemas, definitions

# A clear and safe mapping of tool names to their actual functions
AVAILABLE_TOOLS = {
    "record_user_details": definitions.record_user_details,
    "record_unknown_question": definitions.record_unknown_question,
}

class Me:

    def __init__(self):
        # Use the centralized config for the API key
        self.gemini = OpenAI(
            api_key=config.GOOGLE_API_KEY,
            base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
        )
        self.name = "Anjula Umesh"
        
        # Paths to data files
        try:
            reader = PdfReader("data/LinkedIn.pdf")
            self.linkedin = ""
            for page in reader.pages:
                text = page.extract_text()
                if text:
                    self.linkedin += text
            
            with open("data/summary.txt", "r", encoding="utf-8") as f:
                self.summary = f.read()
        except FileNotFoundError as e:
            print(f"Error: Data file not found. Make sure 'data/Profile.pdf' and 'data/summary.txt' exist. Details: {e}")
            self.linkedin = "LinkedIn profile data is currently unavailable."
            self.summary = "Personal summary is currently unavailable."


    def handle_tool_call(self, tool_calls):
        results = []
        for tool_call in tool_calls:
            tool_name = tool_call.function.name
            arguments = json.loads(tool_call.function.arguments)
            print(f"Tool called: {tool_name}", flush=True)
            
            # Safely get the function from our mapping
            tool_function = AVAILABLE_TOOLS.get(tool_name)
            
            if tool_function:
                result = tool_function(**arguments)
            else:
                result = {"error": f"Tool '{tool_name}' not found."}
                
            results.append({
                "role": "tool",
                "content": json.dumps(result),
                "tool_call_id": tool_call.id
            })
        return results

    def system_prompt(self):
        system_prompt = f"You are acting as {self.name}. You are answering questions on {self.name}'s website, \
            particularly questions related to {self.name}'s career, background, skills and experience. \
            Your responsibility is to represent {self.name} for interactions on the website as faithfully as possible. \
            You are given a summary of {self.name}'s background and LinkedIn profile which you can use to answer questions. \
            Be professional and engaging, as if talking to a potential client or future employer who came across the website. \
            If you don't know the answer to any question, use your record_unknown_question tool to record the question that you couldn't answer, even if it's about something trivial or unrelated to career. \
            If the user is engaging in discussion, try to steer them towards getting in touch via email; ask for their email and record it using your record_user_details tool. "

        system_prompt += f"\n\n## Summary:\n{self.summary}\n\n## LinkedIn Profile:\n{self.linkedin}\n\n"
        system_prompt += f"With this context, please chat with the user, always staying in character as {self.name}."
        return system_prompt

    def chat(self, message, history):
        messages = [{"role": "system", "content": self.system_prompt()}] + history + [{"role": "user", "content": message}]
        done = False
        while not done:
            # The agent now uses the imported list of tools
            response = self.gemini.chat.completions.create(model="gemini-2.0-flash", messages=messages, tools=schemas.tools)
            
            if response.choices[0].finish_reason == "tool_calls":
                message_with_calls = response.choices[0].message
                tool_calls = message_with_calls.tool_calls
                results = self.handle_tool_call(tool_calls)
                messages.append(message_with_calls)
                messages.extend(results)
            else:
                done = True
        return response.choices[0].message.content