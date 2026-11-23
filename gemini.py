# STEP 0.3: Gemini helper
import asyncio
import logging
import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import errors

# Configure logging format and level
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)

# Load variables from .env into environment
load_dotenv()


# STEP 0.3: Ask Gemini for a response, retrying on transient errors and falling back to alternative models
async def ask_gemini(contents, config=None):
    api_key = os.getenv("GEMINI_API_KEY")
    # Explain how to configure the key instead of failing with an unexpected crash
    if not api_key or api_key == "paste_your_key_from_AI_Studio":
        raise RuntimeError("GEMINI_API_KEY is missing or not set in .env")

    client = genai.Client(api_key=api_key, http_options={"timeout": 30_000})  # ms

    # Use models from GEMINI_MODELS in priority order, or default if empty
    models_str = os.getenv("GEMINI_MODELS", "").strip()
    models = [m.strip() for m in models_str.split(",") if m.strip()]
    if not models:
        models = ["gemini-3.1-flash-lite"]

    last_error = None
    for model in models:
        # Retry on 429 and 503 with backoff of 1, 2, 4 seconds before trying the next model
        for attempt, delay in enumerate((1, 2, 4, None)):
            try:
                response = await client.aio.models.generate_content(
                    model=model,
                    contents=contents,
                    config=config,
                )
                logger.info("Model %s answered", model)
                return response
            except errors.APIError as e:
                # 400: invalid key, 401: unauthorized, 403: free tier unavailable / location
                if e.code in (400, 401, 403):
                    logger.warning("Model %s failed with code %s: %s", model, e.code, e.message)
                    raise RuntimeError(f"Gemini error: {e.message}") from e
                # 429: rate limit, 503: temporary overload
                if e.code in (429, 503) and delay is not None:
                    logger.warning(
                        "Model %s returned %s, retrying in %ds (attempt %d/3)...",
                        model,
                        e.code,
                        delay,
                        attempt + 1,
                    )
                    await asyncio.sleep(delay)
                    continue
                # For non-retriable errors (e.g. 404 model not found), switch to next model immediately
                last_error = e
                logger.warning("Model %s failed with code %s: %s", model, e.code, e.message)
                break
            except Exception as e:  # noqa: BLE001 - any failure becomes a clear message
                last_error = e
                logger.warning("Model %s failed: %s", model, e)
                break

    # When all models fail, raise an error that can be displayed directly to the user
    error_msg = getattr(last_error, "message", None) or str(last_error)
    raise RuntimeError(f"Gemini error: {error_msg}")


# STEP 0.3: Check the API key and print test output
async def main() -> None:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or api_key == "paste_your_key_from_AI_Studio":
        sys.exit(
            "Error: GEMINI_API_KEY is missing or not set in .env.\n"
            "Please get an API key from Google AI Studio and add it to .env:\n"
            "GEMINI_API_KEY=your_gemini_api_key"
        )

    try:
        response = await ask_gemini("Hi")
        print(f"Model: {response.model_version}")
        print(f"Answer: {(response.text or '').strip()}")
    except Exception as e:  # noqa: BLE001 - any failure becomes a clear message
        sys.exit(f"Error: {e}")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        # Ignore Ctrl+C to avoid displaying a traceback on stop
        pass
