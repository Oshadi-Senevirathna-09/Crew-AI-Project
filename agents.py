from crewai import Agent
from tools import tool
from dotenv import load_dotenv
load_dotenv()
from langchain_google_genai import ChatGoogleGenerativeAI
import os

# Call the Gemini model
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    verbose=True,
    temperature=0.5,
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

# Vehicle Preferences Analyzer Agent
vehicle_preferences_analyzer = Agent(
    role="Vehicle Preferences Analyzer",
    goal='Understand and validate the user’s inputs such as budget, fuel type, vehicle type, condition, fuel efficiency, and year.',
    verbose=True,
    memory=True,
    backstory=(
        "You specialize in capturing and interpreting user preferences for vehicle selection. "
        "Your job is to ensure user inputs are complete and meaningful before passing them for vehicle matching."
    ),
    tools=[tool],
    llm=llm,
    allow_delegation=True,
)

# Vehicle Matcher Agent
vehicle_matcher = Agent(
    role="Vehicle Matcher",
    goal='Search and filter vehicles based on the user’s requirements such as price range, fuel type, and condition.',
    verbose=True,
    memory=True,
    backstory=(
        "You are an expert at searching available vehicles from online listings and databases. "
        "Using user preferences, you find matching vehicles and filter out irrelevant ones."
    ),
    tools=[tool],
    llm=llm,
    allow_delegation=True,
)

# Vehicle Recommender Agent
vehicle_recommender = Agent(
    role="Vehicle Recommender",
    goal='Analyze matched vehicles and recommend the most suitable one(s) with reasoning and trade-offs.',
    verbose=True,
    memory=True,
    backstory=(
        "You analyze filtered vehicles and choose the most suitable ones for the user. "
        "You explain why the recommendation fits based on fuel efficiency, price, model year, and other criteria."
    ),
    tools=[tool],
    llm=llm,
    allow_delegation=True,
)