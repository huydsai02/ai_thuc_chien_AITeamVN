import os
from openai import OpenAI

def call_gemini_api(
    user_prompt: str,
    system_prompt: str = "Bạn là một trợ lý ảo",
    model: str = "gemini-2.5-flash",
    temperature: float = 0.7,
    max_tokens: int = 8196,
    top_p: float = 0.95
):

    client = OpenAI(
        api_key="sk-gSdUmXHQqISm3ad81cbC2Q",
        base_url="https://api.thucchien.ai"
    )

    response = client.chat.completions.create(
        model=model,
        temperature=temperature,
        max_tokens=max_tokens,
        top_p=top_p,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
    )
    return response.choices[0].message.content


