	
from google import genai


client = genai.Client(api_key=open("KEY.txt","r").read()) 

chat = client.chats.create(model="gemini-3.5-flash")       
G = chat.send_message("台灣大學成立於民國幾年?  10字以內簡答")

print("G:", G.text)