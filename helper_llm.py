from openai import OpenAI

client=OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

def ask(prompt, temperature):
    r = client.chat.completions.create(
        model="gemma4",
        messages=[
        {"role": "system", "content": "You are a concise assistant."},
        {"role": "user", "content": prompt},
        ],
        temperature=temperature,
        max_tokens=500,
    )
    return r

# for temp in (0, 1.0):
#     print(f"--- temperature {temp} ---")
#     for _ in range(3):
#         r = ask("Write a one-sentence tagline for a customer-service app.", temp)
#         print(r.choices[0].message.content)

languageQuestions={
    "en": "What is computer in one line?",
    "in": "कंप्यूटर क्या है, एक लाइन में?",
    "ch": "用一句話來說，電腦是什麼？"
}

# for (k, v) in languageQuestions.items():
#     print(f"--- language {k} - {v} ---")
#     r = ask(v, 1.0)
#     print(r.choices[0].message.content)
#     print(r.usage)

vaguePrompts = ["The sun is shining brightly.", "I enjoy drinking coffee in the morning.", "We are planning a trip next month."]

# for prompt in vaguePrompts:
#     print(f"--- Vague prompt: {prompt} ---")
#     r = ask(prompt, 1.0)
#     print(r.choices[0].message.content)

grounding=ask("""**ACME Corporation: General Human Resources Policy Manual (Excerpt)**

**Effective Date:** [Current Date]
**Policy ID:** HR-ACME-001

**1. Mission & Core Values**
ACME Corporation is dedicated to the relentless pursuit of optimal efficiency and the production of moderately successful, yet highly innovative, products. We value diligence, adherence to procedure, and the enthusiastic completion of assigned tasks, regardless of feasibility.

**2. Employment Status & Hiring**
All employees are hired based on demonstrated aptitude and willingness to comply with established corporate protocols. Employment is "at-will," meaning either the employee or ACME may terminate the relationship at any time, with or without cause, provided the termination is documented via Form 37-B.

**3. Workplace Conduct & Ethics**
Employees must maintain a professional demeanor and adhere strictly to all departmental guidelines. Unauthorized experimentation, the introduction of non-standardized materials, or the unauthorized modification of corporate assets is strictly prohibited. Any perceived deviation from the established norm must be reported immediately to a supervisor for review.

**4. Compensation & Benefits**
Compensation is determined by role, seniority, and the perceived value of the employee's contribution to the overall corporate output. Benefits include standard""", 1.0)
print('grounding:', grounding.choices[0].message.content)

    