import httpx

from app.core.config import Config, config


async def talk_to_llm(message: str, config: Config = config) -> str:
    """
    talk_to_llm(message) -> str

    Getting an output from LLM model response.
    """
    if not config.llm_api_key:
        raise ValueError("Missing configuration: llm_api_key is not set.")
    if not config.llm_model:
        raise ValueError("Missing configuration: llm_model is not set.")

    api_key = config.llm_api_key.get_secret_value().strip()
    llm_model = config.llm_model

    url = "https://api.openai.com/v1/responses"
    headers = {
        "Content-Type" : "application/json",
        "Authorization" : f"Bearer {api_key}",
    }
    payload = {
        "model": llm_model,
        "input": message,
    }

    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(url, headers=headers, json=payload, timeout=30.0)
            response.raise_for_status()
            data = response.json()

    except httpx.HTTPStatusError as exc:
        raise RuntimeError(f"OpenAI API Error {exc.response.status_code}")

    except httpx.RequestError:
        raise RuntimeError("Network Error talking to OpenAI")


    generated_text = "".join(
        content["text"]
        for item in data["output"]
        if item["type"] == "message"
        for content in item["content"]
        if content["type"] == "output_text"
    )

    return generated_text
