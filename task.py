from crewai import Task
from tools import tool
from agents import vehicle_preferences_analyzer, vehicle_matcher, vehicle_recommender

def create_tasks(user_inputs):
    """Simplified tasks to reduce model load and improve reliability"""
    price = user_inputs["price"]
    fuel_type = user_inputs["fuel_type"]
    vehicle_type = user_inputs["vehicle_type"]
    condition = user_inputs["condition"]
    fuel_efficiency = user_inputs["fuel_efficiency"]
    vehicle_year = user_inputs["vehicle_year"]

    preferences_analyzer_task = Task(
        description=(
            f"Summarize and confirm the user's vehicle preferences:\n"
            f"- Price: {price}\n"
            f"- Fuel type: {fuel_type}\n"
            f"- Type: {vehicle_type}\n"
            f"- Condition: {condition}\n"
            f"- Fuel efficiency: {fuel_efficiency}\n"
            f"- Min year: {vehicle_year}\n\n"
            f"Return a clear, structured list of preferences."
        ),
        agent=vehicle_preferences_analyzer,
        tools=[tool],
        expected_output="Structured preferences list (bullet points or JSON)."
    )

    matcher_task = Task(
        description=(
            "Using the structured preferences, find up to 5 vehicles that match. "
            "Include make, model, fuel type, year, and price for each."
        ),
        agent=vehicle_matcher,
        tools=[],
        expected_output="List of 3–5 matched vehicles with basic specs."
    )

    recommender_task = Task(
    description=(
        "From the matched vehicles, select the 3 best options for the user. For each vehicle:\n\n"
        "- Give the **vehicle name** clearly as a heading.\n"
        "- Include a friendly summary of why it's a great choice.\n"
        "- List **Pros** in simple bullet points.\n"
        "- List **Cons** in simple bullet points.\n\n"
        "Format the final output in a clean, readable, and user-friendly way. "
        "Avoid technical jargon and keep the language conversational."
    ),
    agent=vehicle_recommender,
    tools=[],
    expected_output="A friendly comparison of the top 3 vehicles with headings, pros, and cons for each."
)

    return [preferences_analyzer_task, matcher_task, recommender_task]
