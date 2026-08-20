from fastapi import FastAPI  # type: ignore
from fastapi.responses import StreamingResponse  # type: ignore
from google import genai # type: ignore
from google.genai import types # type: ignore
import json

app = FastAPI()

@app.get("/api")
def idea():
  
    def event_stream():
        client = genai.Client(
        api_key=os.environ.get("GEMINI_API_KEY"),
    )

        model = "gemma-4-31b-it"
        contents = [
            types.Content(
                role="user",
                parts=[
                    types.Part.from_text(text="""Provide me the current news in a short summary, formatted with headings, sub-headings and bullet points"""),
                ],
            ),
        ]
        tools = [
            types.Tool(googleSearch=types.GoogleSearch(
            )),
        ]
        generate_content_config = types.GenerateContentConfig(
            thinking_config=types.ThinkingConfig(
                thinking_level="HIGH",
            ),
            tools=tools,
        )

        for chunk in client.models.generate_content_stream(
            model=model,
            contents=contents,
            config=generate_content_config,
        ):
            if text := chunk.text:

                lines = text.split("\n")
                for line in lines[:-1]:
                    yield f"data: {line}\n\n"
                    yield "data:  \n"
                yield f"data: {lines[-1]}\n\n"

    return StreamingResponse(event_stream(), media_type="text/event-stream")