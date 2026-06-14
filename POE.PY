from fastapi import FastAPI, Request
from fastapi.responses import StreamingResponse
import requests
import uvicorn
import json

app = FastAPI()

# Yeh aapki secret key hai jo Poe screen par dikh rahi hai
ACCESS_KEY = "laUxybxK8Jap22ayCeKOQbfcQGthXe7X" 

@app.post("/")
async def poe_bot_server(request: Request):
    # Poe ki request verify karne ke liye check
    auth_header = request.headers.get("Authorization")
    if not auth_header or ACCESS_KEY not in auth_header:
        return {"error": "Unauthorized"}

    body = await request.json()
    
    # User ne jo prompt likha hoga, woh yahan milega
    user_prompt = body["query"][-1]["content"]
    
    # Pollinations AI se free high-quality image link generate karna
    encoded_prompt = user_prompt.replace(" ", "%20")
    image_url = f"https://image.pollinations.ai/p/{encoded_prompt}?width=1024&height=1024&model=flux"

    # Poe ko response bhejna text format mein image link ke sath
    async def event_generator():
        response_text = f"Here is your werewolf scene:\n![Generated Image]({image_url})"
        yield f"event: text\ndata: {json.dumps({'text': response_text})}\n\n"
        yield "event: done\ndata: {}\n\n"

    return StreamingResponse(event_generator(), media_type="text/event-stream")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)