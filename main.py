from agents import Agent, Runner
from config import model, config, openai_api_key
from data import load_profiles
# from whatsapp import send_whatsapp_message
# import json

rishta_agent = Agent(
    name="RishtaAgent",
    instructions=(
        "You are a Rishta Finder Agent. You have a list of registered profiles "
        "with details like name, age, education, city, and preferences. "
        "When a user gives requirements, find the best matching profile(s) "
        "and present them clearly."
    ),
    model=model
)

async def rishta_finder(requirements: str):
    profiles = load_profiles()
    profiles_txt = "\n".join([str(p) for p in profiles])
    
    prompt = f"""
    User Requirements: {requirements}
    Registered Profiles: {profiles_txt}
    
    Please find the best matching profile(s) based on the requirements."""
    
    result = await Runner.run(
        starting_agent=rishta_agent,
        input=prompt,
        run_config=config
    )
    return result.final_output