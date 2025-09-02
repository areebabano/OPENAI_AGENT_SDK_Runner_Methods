# ----------------------------- Runner.run_sync --------------------------------------

import os

from dotenv import load_dotenv

from agents import (
    AsyncOpenAI,
    OpenAIChatCompletionsModel,
    Agent,
    Runner
)

load_dotenv()

os.environ["OPENAI_API_KEY"]= os.getenv("OPENAI_API_KEY", "")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"

client: AsyncOpenAI = AsyncOpenAI(
    api_key=GEMINI_API_KEY,
    base_url=BASE_URL
)

model: OpenAIChatCompletionsModel = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=client
)

agent: Agent = Agent(
    name="Python Expert",
    instructions="You are a Python Expert Agent. Explain only Python related queries in detail.",
    model=model
)
    
result: Runner = Runner.run_sync(
    agent,
    "Hy write a python documentation",
)

print("___________________ Runner.run_sync ____________________")
print(result.final_output)



# # -------------------------------- 2. Runner.run_sync ----------------------------------------

import os
import asyncio

from dotenv import load_dotenv

from agents import (
    AsyncOpenAI,
    OpenAIChatCompletionsModel,
    Agent,
    Runner
)

load_dotenv()

os.environ["OPENAI_API_KEY"]= os.getenv("OPENAI_API_KEY", "")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"

client: AsyncOpenAI = AsyncOpenAI(
    api_key=GEMINI_API_KEY,
    base_url=BASE_URL
)

model: OpenAIChatCompletionsModel = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=client
)

async def main():
    agent: Agent = Agent(
        name="Python Expert",
        instructions="You are a Python Expert Agent. Explain only Python related queries in detail.",
        model=model
    )
    
    result: Runner = await Runner.run(
        agent,
        "Hy write a python documentation",
    )

    print("___________________ Runner.run ____________________")
    
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())


# -------------------------------------- 3. Runner.run_streamed -------------------------------------

import os
import asyncio

from dotenv import load_dotenv

from openai.types.responses import ResponseTextDeltaEvent

from agents import (
    AsyncOpenAI,
    OpenAIChatCompletionsModel,
    Agent,
    Runner
)

load_dotenv()

os.environ["OPENAI_API_KEY"]= os.getenv("OPENAI_API_KEY", "")

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"

client: AsyncOpenAI = AsyncOpenAI(
    api_key=GEMINI_API_KEY,
    base_url=BASE_URL
)

model: OpenAIChatCompletionsModel = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=client
)

async def main():
    agent: Agent = Agent(
        name="Python Expert",
        instructions="You are a Python Expert Agent. Explain only Python related queries in detail.",
        model=model
    )
    
    result: Runner = Runner.run_streamed(
        agent,
        "Hy write a python documentation",
    )

    print("___________________ Runner.run_streamed ____________________")
    
    async for event in result.stream_events():
        if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
            print(event.data.delta, end="", flush=True)

if __name__ == "__main__":
    asyncio.run(main())

