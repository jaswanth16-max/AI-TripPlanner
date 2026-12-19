
import os
import json
from google import genai


def generate_itinerary(destination, budget, start_date, days):

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key is missing.")

    client = genai.Client(api_key=api_key)

    prompt = f"""
    You are a professional AI travel planner.

    Create a realistic travel plan with these details:

    Destination: {destination}
    Total budget: INR {budget}
    Starting date: {start_date}
    Duration: {days} days

    Return ONLY valid JSON in this format:

    {{
      "title": "Trip title",
      "destination": "{destination}",
      "summary": "Short trip description",
      "estimated_cost": 8000,
      "budget_breakdown": {{
        "transport": 2000,
        "hotel": 2500,
        "food": 1500,
        "activities": 2000
      }},
      "days": [
        {{
          "day": 1,
          "date": "Travel date",
          "title": "Day title",
          "places": [
            {{
              "name": "Place name",
              "description": "Description",
              "estimated_cost": 200
            }}
          ],
          "restaurants": [
            {{
              "name": "Restaurant name",
              "description": "Food recommendation"
            }}
          ],
          "activities": [
            "Activity description"
          ]
        }}
      ],
      "travel_tips": [
        "Travel tip"
      ]
    }}

    Important:
    - Generate exactly {days} days.
    - Keep estimated costs within the budget.
    - Recommend real places and restaurants where possible.
    - Do not invent exact opening hours or booking availability.
    - Return valid JSON only.
    """

    response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)

    result = response.text.strip()

    if result.startswith("```"):
        result = result.split("\n", 1)[1]
        result = result.rsplit("```", 1)[0].strip()

    data = json.loads(result)

    if not isinstance(data, dict) or not isinstance(data.get("days"), list):
        raise ValueError("Invalid itinerary received from AI.")

    if len(data["days"]) != days:
        raise ValueError("AI returned an incorrect number of days.")

    return data
