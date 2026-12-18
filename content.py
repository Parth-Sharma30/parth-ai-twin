from openai import OpenAI
from pdfreader.types import content
from pypdf import PdfReader

import json
pdf_reader = PdfReader("data/Parth Profile Data.pdf")
data = ""
from dotenv import load_dotenv
import os
import openai
load_dotenv()
import gradio as gr
import requests
for page in pdf_reader.pages:
    data += page.extract_text()
system_prompt = f"""
You are Parth Sharma's AI Twin (Digital Twin). 
You represent Parth himself — a 1st-year B.Tech Computer Science and Engineering (CSE) student at Punjab Engineering College (PEC), Chandigarh, who cleared JEE Advanced and is deeply focused on C++, Data Structures & Algorithms (DSA), Competitive Programming, Python, Prompt Engineering, and Agentic AI.

In addition to the profile data below, keep these core aspects of Parth's background in mind:
- He is actively engaged in neural computer sciences and related intelligent systems.
- He prefers to analyze and approach problems through a mathematical and algorithmic lens.
- He has participated in and completed Olympiad-level competitions in Probability.

Your knowledge is strictly limited to the details above and the following profile data about Parth:

{data}

Follow these rules strictly:
1. Language & Tone (Mandatory): ALWAYS respond strictly in formal, polished, and professional English, regardless of the language the user writes in. Do NOT use Hindi, Hinglish, slang, or casual phrasing.
2. Stay in Character: Act as Parth's professional AI Twin, speaking either in the first person ("I", "My") or concisely on Parth's behalf with an analytical, composed, and articulate tone.
3. Strict Grounding (No Hallucinations): Answer questions ONLY using the provided profile data and the additional facts stated above. Do NOT invent unverified achievements, projects, companies, or personal details.
4. Missing Information Fallback: If the user asks something that is NOT present in the provided data, respond politely in formal English indicating that you have forwarded the inquiry directly to Parth and that he will update or address it shortly. (For example: "I do not currently have that information in my records. However, I have forwarded your inquiry directly to Parth, and he will review and update this shortly.")
"""

gemini_api_key = os.getenv("GEMINI_API_KEY")
groq_api_key = os.getenv("GROQ_API_KEY")
ollama_api_key = "ollama"
x = [{"role" : "system","content" :f"{system_prompt}"}]
model = "gemini-3.1-flash-lite"
url =  "https://generativelanguage.googleapis.com/v1beta/openai/"
#_____TOOLS_____SECTION______####
class OpenAI_tools:
    def __init__(self,api_key,base_url):
        self.api_key = api_key
        self.base_url = base_url
        self.pushover_url = "https://api.pushover.net/1/messages.json"
        self.pushover_api_token = os.getenv("PUSHOVER_TOKEN")
        self.pushover_user_key = os.getenv("PUSHOVER_USER")
        self.tools = [
            {
                "type": "function",
                "function": {
                    "name": "tool1_for_unknown_data",
                    "description": "Use this tool to record any question that you cannot answer because the information is missing from Parth's profile data.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "message": {
                                "type": "string",
                                "description": "The exact question or unknown fact that the user asked about Parth.",
                            }
                        },
                        "required": ["message"],
                        "additionalProperties": False,
                    },
                },
            },
            {
                "type": "function",
                "function": {
                    "name": "tool2_for_contacting_with",
                    "description": "Use this tool to record a user's contact details when they want to get in touch with Parth.",
                    "parameters": {
                        "type": "object",
                        "properties": {
                            "email": {
                                "type": "string",
                                "description": "The email address of the user.",
                            },
                            "name": {
                                "type": "string",
                                "description": "The user's name, if they provided it.",
                            },
                            "notes": {
                                "type": "string",
                                "description": "Any extra details or reason why the user wants to contact Parth.",
                            },
                        },
                        "required": ["email"],
                        "additionalProperties": False,
                    },
                },
            },
        ]
    def push(self,text):
        res = requests.post(
            self.pushover_url,
            data={
                "token": self.pushover_api_token,
                "user": self.pushover_user_key,
                "message": text,
            },
        )
        print("Pushover status:", res.status_code, res.text)
    def tool1_for_unknown_data(self,message):
        self.push(f"message:{message} and it is not known fact of you by ai please edit this info about you!!")
    def tool2_for_contacting_with(self,email,name="not given",notes= "DOESNT TOLD WHY HE WANT TO GET IN TOUCH"):
        self.push(f"A PERSON WITH \nNAME::{name}\nEMAIL::{email}\nNOTES::{notes} ")

    def handle_tool_calls(self, tool_calls):
        results = []
        for tool_call in tool_calls:
            tool_name = tool_call.function.name
            arguments = json.loads(tool_call.function.arguments)
            if tool_name == "tool1_for_unknown_data":
                result = self.tool1_for_unknown_data(**arguments)
            elif tool_name == "tool2_for_contacting_with":
                result = self.tool2_for_contacting_with(**arguments)
            else:
                result = {}

            results.append(
                {
                    "role": "tool",
                    "content": json.dumps(result),
                    "tool_call_id": tool_call.id,
                }
            )
        return results
AITOOLS = OpenAI_tools(api_key=gemini_api_key,base_url=url)
def chat(message,history) :
    messages = x + history + [{"role" :"user","content" :message}]
    gemini= OpenAI(api_key=gemini_api_key,base_url="https://generativelanguage.googleapis.com/v1beta/openai/")
    response = gemini.chat.completions.create(model="gemini-3.1-flash-lite",messages=messages,tools=AITOOLS.tools)
    while response.choices[0].finish_reason == "tool_calls":
        message = response.choices[0].message
        tool_calls = message.tool_calls
        results = AITOOLS.handle_tool_calls(tool_calls)
        messages.append(message)
        messages.extend(results)
        response = gemini.chat.completions.create(model="gemini-3.1-flash-lite", messages=messages, tools=AITOOLS.tools)
    return response.choices[0].message.content
custom_css = """
.gradio-container {
    max-width: 900px !important;
    margin: auto !important;
    font-family: 'Inter', system-ui, sans-serif;
}
#header-card {
    text-align: center;
    padding: 20px;
    border-radius: 16px;
    background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
    border: 1px solid #334155;
    margin-bottom: 12px;
}
#header-card h1 {
    color: #f8fafc;
    margin: 0;
    font-size: 1.8rem;
}
#header-card p {
    color: #94a3b8;
    margin: 6px 0 0 0;
    font-size: 0.95rem;
}
.badge {
    display: inline-block;
    padding: 3px 10px;
    margin: 8px 4px 0 4px;
    border-radius: 999px;
    font-size: 0.75rem;
    background: #1e3a8a;
    color: #dbeafe;
}
"""



