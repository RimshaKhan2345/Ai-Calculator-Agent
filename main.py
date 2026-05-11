import os
from agents import RunConfig,AsyncOpenAI,OpenAIChatCompletionsModel
from dotenv import load_dotenv

load_dotenv()
openrouter_api_key = os.getenv("OPENROUTER_API_KEY")

if not openrouter_api_key:
    raise ValueError("OPENROUTER_API_KEY not found in environment variables. Please set it in your .env file.")

openrouter_client: AsyncOpenAI = AsyncOpenAI(
    api_key=openrouter_api_key,
    base_url="https://openrouter.ai/api/v1",
)

llm_model: OpenAIChatCompletionsModel = OpenAIChatCompletionsModel(
    model="openai/gpt-3.5-turbo",
    openai_client=openrouter_client,
)

config = RunConfig(
model=llm_model,
model_provider=openrouter_client,
tracing_disabled=True
)
