import google.generativeai as genai

# Configure with your API key - REPLACE WITH YOUR ACTUAL KEY
genai.configure(api_key="YOUR_GEMINI_API_KEY_HERE")

model = genai.GenerativeModel("gemini-pro")

def generate_learning_path(goal, skills):
    """
    Generate structured learning path using Gemini AI
    """
    prompt = f"""
    Student career goal: {goal}
    Current skills: {skills}

    Generate a detailed, structured step-by-step learning roadmap.
    Include:
    1. Prerequisites needed
    2. Core concepts to learn
    3. Recommended projects
    4. Learning resources
    5. Timeline estimate (weeks/months)

    Format the response in a clear, easy-to-follow structure.
    """

    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Here's a basic roadmap for {goal}: Focus on mastering {skills} and building projects."