from crewai import Crew, Process
from task import create_tasks
from agents import vehicle_preferences_analyzer, vehicle_matcher, vehicle_recommender

# Create tasks dynamically based on user input
user_inputs = {
    "price": "3,000,000 LKR",
    "fuel_type": "Petrol",
    "vehicle_type": "SUV",
    "condition": "Used",
    "fuel_efficiency": "15 km/l",
    "vehicle_year": "2018"
}

# Generate task list
tasks = create_tasks(user_inputs)

# Create the Crew
crew = Crew(
    agents=[vehicle_preferences_analyzer, vehicle_matcher, vehicle_recommender],
    tasks=tasks,
    process=Process.sequential
)

# Start task execution
result = crew.kickoff(inputs=user_inputs)

print(result)
