import asyncio
import threading

# Ensure compatibility with non-main threads
if threading.current_thread() is not threading.main_thread():
    try:
        asyncio.get_event_loop()
    except RuntimeError:
        asyncio.set_event_loop(asyncio.new_event_loop())

import gradio as gr
from crewai import Crew, Process
from agents import vehicle_preferences_analyzer, vehicle_matcher, vehicle_recommender
from task import create_tasks

# Define recommendation function with loading animation
def recommend_vehicles(price, fuel_type, vehicle_type, condition, fuel_efficiency, vehicle_year):
    # Show loading message first
    loading_message = "🚗💨 **Loading Vehicles...**\n\nPlease wait while our AI agents analyze your preferences."
    yield loading_message

    # Prepare user inputs
    user_inputs = {
        "price": price,
        "fuel_type": fuel_type,
        "vehicle_type": vehicle_type,
        "condition": condition,
        "fuel_efficiency": fuel_efficiency,
        "vehicle_year": str(vehicle_year),
    }

    # Create tasks and crew
    tasks = create_tasks(user_inputs)
    crew = Crew(
        agents=[vehicle_preferences_analyzer, vehicle_matcher, vehicle_recommender],
        tasks=tasks,
        process=Process.sequential,
    )

    # Run crew and get result
    result = crew.kickoff(inputs=user_inputs)

    # Show final result as markdown (do NOT replace \n with <br>)
    yield result

# Create Gradio UI
with gr.Blocks(title="🚗 AI Vehicle Recommender") as demo:
    gr.Markdown("## 🚗 AI Vehicle Recommender")
    gr.Markdown("🔍 **Get the top 3 vehicles recommended for you** based on your preferences.")

    price = gr.Textbox(label="💰 Price Range (e.g., '9,000,000 LKR')", value="9,000,000 LKR")
    fuel_type = gr.Dropdown(["Petrol", "Diesel", "Hybrid", "Electric"], label="⛽ Fuel Type")
    vehicle_type = gr.Dropdown(["Sedan", "SUV", "Hatchback", "Van", "Cab"], label="🚘 Vehicle Type")
    condition = gr.Dropdown(["Brand New", "Used"], label="🆕 Condition")
    fuel_efficiency = gr.Textbox(label="📈 Desired Fuel Efficiency (e.g., '15 km/l')", value="15 km/l")
    vehicle_year = gr.Slider(1970, 2025, value=2000, step=1, label="📅 Minimum Year of Manufacture")

    recommend_btn = gr.Button("🔍 Recommend Vehicles")
    output = gr.Markdown()

    # Connect button to function
    recommend_btn.click(
        recommend_vehicles,
        inputs=[price, fuel_type, vehicle_type, condition, fuel_efficiency, vehicle_year],
        outputs=output
    )

# Launch app
demo.launch()
