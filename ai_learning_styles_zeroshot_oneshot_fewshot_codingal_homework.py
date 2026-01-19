from openai import OpenAI

CHATGPT_API_KEY = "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"

client = OpenAI(api_key=CHATGPT_API_KEY)

def generate_response(prompt, temperature=0.3):
  try:
    response = client.chat.completions.create(
      model="gpt-4o-mini",
      messages=[{"role": "user", "content": prompt}],
      temperature=temperature
    )
    return response.choices[0].message.content
  except Exception as e:
    return f"Error: {str(e)}"

def run_activity():
    category = input("Enter a category (e.g., animal, food, city): ")
    item = input(f"Enter a specific {category} to classify: ")

    print("\n---ZERO-SHOT LEARNING---")
    zero_shot = f"Is {item} a {category}? Answer yes or no."
    print(f"Prompt: {zero_shot}")
    print(f"Response: {generate_response(zero_shot)}")

    print("\n---ONE-SHOT LEARNING---")
    one_shot = f"""Determine if the item belongs to the category.

    Example:
    Category: fruit
    Item: apple
    Answer: Yes, apple is a fruit.

    Now you try:
    Category: {category}
    Item: {item}
    Answer: """
    print(f"Response: {generate_response(one_shot)}")
    
    print("\n---FEW-SHOT LEARNING---")
    few_shot = f"""Determine if the item belongs to the category.

    Example 1:
    Category: fruit
    Item: apple
    Answer: Yes, apple is a fruit.

    Example 2:
    Category: fruit
    Item: carrot
    Answer: No, carrot is not a fruit. It's a vegetable.

    Example 3:
    Category: vehicle
    Item: bicycle
    Answer: Yes, bicycle is a vehicle.

    Now you try:
    Category: {category}
    Item: {item}
    Answer: """
    print(f"Response: {generate_response(few_shot)}")

    print("\n---CREATIVE FEW-SHOT EXAMPLE---")
    creative_prompt = f"""Write a one-sentence story about the given word.

    Example 1:
    Word: moon
    Story: The computer sighed as another cup of coffee was spilled on its keyboard. 

    Word: {item}
    Story:"""
    print(f"Response: {generate_response(creative_prompt, temperature=0.7)}")

    print("\n---REFLECTION QUESTIONS---")
    print("1. How did the response differ between zero-shot, one-shot, and few-shot approaches?")
    print("2. Which approach gave the most helpful or accurate response?")
    print("3. How did the examples in the few-shot prompt influence the model's output?")

if __name__ == "__main__":
  run_activity()

secretapi="s#k-proj-IKR1B_lP1UprOTS3KeohsFQSRudjX-iI6dMnukZTmOXvyGx-496M6bguQGCCYPJxxvYxLH6OlHT3BlbkFJ2JWKE9tWEK3zEuh74TxaleJRlzTu6IUMbIY7_O4r08OxTYCcsvW-wO57mnJBx_pa60Ra0wG7QA"