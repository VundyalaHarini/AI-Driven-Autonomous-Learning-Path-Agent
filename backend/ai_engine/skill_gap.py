# Skill requirements for different career goals
required_skills = {
    "AI Engineer": [
        "Python",
        "Statistics",
        "Machine Learning",
        "Deep Learning",
        "Data Structures",
        "Projects"
    ],
    "Data Scientist": [
        "Python",
        "Statistics",
        "Machine Learning",
        "Data Visualization",
        "SQL",
        "Projects"
    ],
    "Web Developer": [
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "Backend",
        "Projects"
    ],
    "Mobile Developer": [
        "Java/Kotlin",
        "Android",
        "UI Design",
        "APIs",
        "Firebase"
    ],
    "Machine Learning Engineer": [
        "Python",
        "Statistics",
        "Machine Learning",
        "Deep Learning",
        "MLOps",
        "Projects"
    ],
    "DevOps Engineer": [
        "Linux",
        "Docker",
        "Kubernetes",
        "CI/CD",
        "Cloud",
        "Scripting"
    ]
}

def analyze_gap(goal, user_skills):
    """
    Compare user skills with required skills and return missing skills
    """
    # Convert user skills to lowercase for comparison
    user_skills = [skill.strip().lower() for skill in user_skills]
    
    # Get required skills for the selected career
    required = required_skills.get(goal, [])
    
    missing_skills = []
    
    for skill in required:
        if skill.lower() not in user_skills:
            missing_skills.append(skill)
    
    return missing_skills