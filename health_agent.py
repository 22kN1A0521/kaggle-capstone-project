import random
from datetime import datetime
import json
import os

class HealthDietAgent:
    def __init__(self):
        self.user_data = {}
        self.load_data()
        
    def load_data(self):
        if os.path.exists('user_data.json'):
            with open('user_data.json', 'r') as f:
                self.user_data = json.load(f)
    
    def save_data(self):
        with open('user_data.json', 'w') as f:
            json.dump(self.user_data, f)
    
    def get_bmi_category(self, height, weight):
        """Calculate BMI and return category"""
        height_m = height / 100  # convert cm to m
        bmi = weight / (height_m ** 2)
        
        if bmi < 18.5:
            return "underweight", bmi
        elif 18.5 <= bmi < 25:
            return "normal weight", bmi
        elif 25 <= bmi < 30:
            return "overweight", bmi
        else:
            return "obese", bmi
    
    def get_workout_plan(self, fitness_level, goal):
        """Generate a basic workout plan"""
        plans = {
            'beginner': {
                'weight_loss': ["20 min brisk walking", "10 push-ups", "15 squats", "30 sec plank (3 sets)"],
                'muscle_gain': ["3 sets of 8-10 push-ups", "3 sets of 10 squats", "3 sets of 5 pull-ups", "2 min plank"],
                'maintain': ["30 min moderate exercise", "Full body stretch"]
            },
            'intermediate': {
                'weight_loss': ["30 min HIIT", "50 jumping jacks", "20 burpees", "1 min plank"],
                'muscle_gain': ["4 sets of 8-12 reps: bench press, squats, deadlifts", "3 sets of pull-ups to failure"],
                'maintain': ["45 min varied cardio", "Strength training 3x/week"]
            },
            'advanced': {
                'weight_loss': ["45 min intense cardio", "Circuit training", "Sprint intervals"],
                'muscle_gain': ["5x5 strength training", "Progressive overload program", "Compound movements"],
                'maintain': ["Cross-training", "Sports activities", "Regular strength + cardio"]
            }
        }
        return plans.get(fitness_level.lower(), {}).get(goal.lower(), ["No specific plan available"])
    
    def get_diet_recommendation(self, bmi_category, goal):
        """Provide diet recommendations based on BMI and goals"""
        recommendations = {
            'underweight': {
                'weight_loss': "Focus on healthy weight gain with nutrient-dense foods",
                'muscle_gain': "High-protein diet with caloric surplus",
                'maintain': "Balanced diet with adequate calories"
            },
            'normal weight': {
                'weight_loss': "Slight caloric deficit with balanced macros",
                'muscle_gain': "High-protein diet with strength training",
                'maintain': "Balanced diet with regular exercise"
            },
            'overweight': {
                'weight_loss': "Caloric deficit with portion control",
                'muscle_gain': "High-protein diet with controlled calories",
                'maintain': "Balanced diet with regular exercise"
            },
            'obese': {
                'weight_loss': "Significant caloric deficit with medical supervision",
                'muscle_gain': "Focus on weight loss first, then muscle gain",
                'maintain': "Not recommended - focus on healthy weight loss first"
            }
        }
        return recommendations.get(bmi_category, {}).get(goal.lower(), "Consult a nutritionist for personalized advice")
    
    def get_meal_plan(self, bmi_category, goal):
        """Generate a sample meal plan"""
        meals = {
            'underweight': {
                'breakfast': "Oatmeal with nuts, fruits, and honey",
                'snack': "Greek yogurt with granola",
                'lunch': "Grilled chicken with quinoa and vegetables",
                'snack2': "Peanut butter banana smoothie",
                'dinner': "Salmon with sweet potato and greens"
            },
            'normal weight': {
                'breakfast': "Scrambled eggs with whole grain toast",
                'snack': "Handful of mixed nuts",
                'lunch': "Grilled chicken salad with olive oil dressing",
                'snack2': "Fruit with cottage cheese",
                'dinner': "Baked fish with brown rice and steamed vegetables"
            },
            'overweight': {
                'breakfast': "Vegetable omelet with whole grain toast",
                'snack': "Apple with almond butter",
                'lunch': "Grilled chicken with mixed greens",
                'snack2': "Carrot and cucumber sticks with hummus",
                'dinner': "Baked chicken with roasted vegetables"
            },
            'obese': {
                'breakfast': "High-protein breakfast (eggs, lean meat, vegetables)",
                'snack': "Handful of nuts",
                'lunch': "Lean protein with non-starchy vegetables",
                'snack2': "Greek yogurt with berries",
                'dinner': "Grilled fish with steamed vegetables"
            }
        }
        
        plan = meals.get(bmi_category, {})
        if goal.lower() == 'weight_loss':
            plan['note'] = "Portion control is key. Drink plenty of water and avoid sugary drinks."
        elif goal.lower() == 'muscle_gain':
            plan['note'] = "Increase protein intake and ensure adequate calories for muscle growth."
        else:
            plan['note'] = "Maintain balanced portions and regular meal times."
            
        return plan

def main():
    agent = HealthDietAgent()
    
    print("\n=== Welcome to Your AI Health & Fitness Assistant! ===\n")
    
    # Get user information
    if not agent.user_data:
        print("Let's get to know you better!")
        name = input("What's your name? ")
        age = int(input("How old are you? "))
        height = float(input("What's your height in cm? "))
        weight = float(input("What's your weight in kg? "))
        fitness_level = input("What's your fitness level? (beginner/intermediate/advanced) ").lower()
        goal = input("What's your primary goal? (weight_loss/muscle_gain/maintain) ").lower()
        
        agent.user_data = {
            'name': name,
            'age': age,
            'height': height,
            'weight': weight,
            'fitness_level': fitness_level,
            'goal': goal,
            'last_updated': str(datetime.now())
        }
        agent.save_data()
    else:
        print(f"Welcome back, {agent.user_data['name']}!")
        update = input("Would you like to update your information? (yes/no): ").lower()
        if update == 'yes':
            agent.user_data['weight'] = float(input(f"Current weight is {agent.user_data['weight']}kg. New weight (press enter to keep current): ") or agent.user_data['weight'])
            agent.user_data['goal'] = input(f"Current goal is {agent.user_data['goal']}. New goal (weight_loss/muscle_gain/maintain, press enter to keep current): ").lower() or agent.user_data['goal']
            agent.user_data['last_updated'] = str(datetime.now())
            agent.save_data()
    
    # Calculate BMI and get recommendations
    bmi_category, bmi_value = agent.get_bmi_category(agent.user_data['height'], agent.user_data['weight'])
    workout_plan = agent.get_workout_plan(agent.user_data['fitness_level'], agent.user_data['goal'])
    diet_recommendation = agent.get_diet_recommendation(bmi_category, agent.user_data['goal'])
    meal_plan = agent.get_meal_plan(bmi_category, agent.user_data['goal'])
    
    # Display results
    print("\n=== Your Health Summary ===")
    print(f"- BMI: {bmi_value:.1f} ({bmi_category.replace('_', ' ').title()})")
    
    print("\n=== Your Workout Plan ===")
    for i, exercise in enumerate(workout_plan, 1):
        print(f"  {i}. {exercise}")
    
    print("\n=== Diet Recommendation ===")
    print(f"- {diet_recommendation}")
    
    print("\n=== Sample Meal Plan ===")
    for meal, description in meal_plan.items():
        if meal != 'note':
            print(f"- {meal.title()}: {description}")
    
    if 'note' in meal_plan:
        print(f"\nNote: {meal_plan['note']}")
    
    print("\nRemember to stay hydrated and get enough rest! (^_^)")

if __name__ == "__main__":
    main()
