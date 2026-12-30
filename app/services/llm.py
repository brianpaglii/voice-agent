import openai
from openai import AsyncOpenAI

from app.core.config import Config, config
from app.services.prompts import INSTRUCTIONS


class EmptyResponseError(Exception):
    """Raised when the LLM returns a valid HTTP 200 but no usable text."""

async def talk_to_llm(message: str, config: Config = config) -> str:
    """
    talk_to_llm(message) -> str

    Getting an output from LLM model response.
    """
    api_key = config.llm_api_key.get_secret_value().strip() if config.llm_api_key else ""
    if not api_key:
        raise ValueError("Missing configuration: llm_api_key is not set.")

    llm_model = (config.llm_model or "").strip()
    if not llm_model:
        raise ValueError("Missing configuration: llm_model is not set.")

    try:
        async with AsyncOpenAI(
            api_key=api_key,
            timeout=30.0,
        ) as client:
            response = await client.responses.create(
                model=llm_model,
                reasoning={"effort": "low"},
                instructions=INSTRUCTIONS,
                input=message,
                max_output_tokens=200,
            )

            if response.status != "completed":
                reason = getattr(response.incomplete_details, "reason", "unknown")
                raise EmptyResponseError(f"Response incomplete (status={response.status}, reason={reason})")

            reply = (response.output_text or "").strip()
            if not reply:
                raise EmptyResponseError("Model returned an empty text response.")

    except openai.AuthenticationError:
        raise RuntimeError("Authentication Failed.")

    except openai.RateLimitError:
        raise RuntimeError("Rate limit exceeded.")

    except openai.APITimeoutError:
        raise RuntimeError("API request timed out.")

    except openai.APIConnectionError:
        raise RuntimeError("Connection Failed.")

    except openai.APIStatusError as e:
        raise RuntimeError(f"API error (status {e.status_code})")

    return reply
