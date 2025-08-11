from dotenv import load_dotenv
import os
from agents import Agent,AsyncOpenAI, OpenAIChatCompletionsModel, RunConfig,Runner

# Load environment variables from .env
load_dotenv()

gemini_api_key = os.getenv("GEMINI_API_KEY")
gemini_base_url = "https://generativelanguage.googleapis.com/v1beta"
# print(f"Gemini API Key: {gemini_api_key}")


if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY is not set. Please ensure it is defined in your .env file.")

# server
external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url=gemini_base_url
)

# model bataya ha api key ka gemini-2.0
model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=external_client
)

# configration
config = RunConfig(
    model=model,
    model_provider=external_client,
    tracing_disabled=True
)

agent = Agent(
    name="Translator",
    instructions="You are a helpful translator always translate urdu sentences into english.",
)
# jab bhi agent banata ha to 2 parem req hota ha ik to create agent and second to get agent info agent name 2 p instruction


# execute the agent
# agent ko run karwana ka liy hamaara pass ik function hota ha run
# runner by defult async hota ha
# d / b sync and async
# but hum usko sync me bhi bana sakte ha
# run function ko run karne ka liy humein agent ka naam dena hota
# aur config dena hota ha

response = Runner.run_sync(
    agent,  # agent ka naam dena hota ha
    input=" میرا نام مدیحہ انصاری ہے۔" ,# input me humein input dena hota ha jo agent ko dena hota ha
   run_config=config    # config me model aur model provider dena hota ha
)

# Runner.run asyn bana raha ha 
# by default asynchronous hota ha
# runsync 3 arguments leta ha
# agent, config, input
# input me hum input dete hain jo agent ko dena hota hai
# response me humein response milta hai
# response me humein agent ka response milta hai

print(response)


#  Last agent: Agent(name="Translator", ...)
# - Final output (str):