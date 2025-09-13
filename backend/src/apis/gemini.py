# pip install google-genai

import os
import dotenv
from google import genai
from google.genai import types
from google.genai.types import HarmCategory, HarmBlockThreshold, SafetySetting

dotenv.load_dotenv()


async def gemini_streamed_request(
    prompt: str | bytes | list[str | bytes],
    system: str = "You are a helpful assistant.",
    schema: types.SchemaUnion | None = None,
    tools: list[types.Tool] | None = None,
    safety_thresold: HarmBlockThreshold = HarmBlockThreshold.BLOCK_NONE,
) -> types.GenerateContentResponse:
    """
    Async Gemini API client using google-genai with streamed response and JSON output.
    """

    client = genai.client.AsyncClient(
        genai.Client._get_api_client(
            api_key=os.getenv("GOOGLE_GENAI_API_KEY", "YOUR_API_KEY_HERE")
        )
    )
    model = "gemini-2.5-flash"
    if isinstance(prompt, str):
        contents = [
            types.UserContent(
                parts=[
                    types.Part.from_text(text=prompt),
                ],
            ),
        ]
    elif isinstance(prompt, bytes):
        contents = [
            types.UserContent(
                parts=[
                    types.Part.from_bytes(data=prompt, mime_type="image/jpeg"),
                ],
            ),
        ]
    elif isinstance(prompt, list):
        parts = map(
            lambda i: (
                types.Part.from_text(text=i)
                if isinstance(i, str)
                else types.Part.from_bytes(data=i, mime_type="image/jpeg")
            ),
            prompt,
        )
        contents = [types.UserContent(parts=list(parts))]
    else:
        raise ValueError("Prompt must be a string, bytes, or a list of strings/bytes.")
    generate_content_config = types.GenerateContentConfig(
        response_schema=schema,
        response_mime_type="application/json" if schema else None,
        system_instruction=system,
        thinking_config=types.ThinkingConfig(thinking_budget=-1),
        safety_settings=[
            SafetySetting(
                category=HarmCategory.HARM_CATEGORY_CIVIC_INTEGRITY,
                threshold=safety_thresold,
            ),
            SafetySetting(
                category=HarmCategory.HARM_CATEGORY_HATE_SPEECH,
                threshold=safety_thresold,
            ),
            SafetySetting(
                category=HarmCategory.HARM_CATEGORY_HARASSMENT,
                threshold=safety_thresold,
            ),
            SafetySetting(
                category=HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT,
                threshold=safety_thresold,
            ),
            SafetySetting(
                category=HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT,
                threshold=safety_thresold,
            ),
        ],
        tools=tools,
    )

    return await client.models.generate_content(
        model=model, contents=contents, config=generate_content_config
    )


# Example usage:
# asyncio.run(gemini_streamed_request("Tell me a joke about cats."))
