import math
import string
import time
import random
import pandas as pd
import matplotlib.pyplot as plt

passwords = {
    "Weak": "123",
    "Medium": "Hello123",
    "Strong": "Ari@9K#72!xP"
}

MAX_ATTEMPTS = 5000

def calculate_character_pool(password):

    pool = 0

    if any(c.islower() for c in password):
        pool += 26

    if any(c.isupper() for c in password):
        pool += 26

    if any(c.isdigit() for c in password):
        pool += 10

    if any(c in string.punctuation for c in password):
        pool += len(string.punctuation)

    return pool

def calculate_entropy(password):

    pool = calculate_character_pool(password)

    if pool == 0:
        return 0

    entropy = len(password) * math.log2(pool)

    return entropy

def classify_password(entropy):

    if entropy < 40:
        return "Weak"

    elif entropy < 70:
        return "Moderate"

    else:
        return "Strong"

def brute_force_simulation(password):

    pool = calculate_character_pool(password)

    search_space = pool ** len(password)

    target_position = random.randrange(
        1, search_space + 1
    )

    start_time = time.perf_counter()

    attempts = 0
    cracked = False
    attempts_to_crack = None

    for attempt in range(1, MAX_ATTEMPTS + 1):

        attempts += 1

        if attempt == target_position:
            cracked = True
            attempts_to_crack = attempt

    elapsed_time = time.perf_counter() - start_time

    attack_speed = attempts / max(elapsed_time, 0.000001)

    return {
        "Attempts": attempts,
        "Cracked": cracked,
        "Attempts to Crack": attempts_to_crack,
        "Execution Time": elapsed_time,
        "Simulation Speed": attack_speed,
        "Search Space": search_space
    }
def estimate_cracking_time(password, guesses_per_second=1000):

    pool = calculate_character_pool(password)

    combinations = pool ** len(password)

    average_attempts = (combinations + 1) / 2

    estimated_seconds = average_attempts / guesses_per_second

    return estimated_seconds
def security_recommendations(password):

    recommendations = []

    if len(password) < 15:
        recommendations.append(
            "Increase password length."
        )

    if not any(c.isupper() for c in password):
        recommendations.append(
            "Consider uppercase letters."
        )

    if not any(c.isdigit() for c in password):
        recommendations.append(
            "Consider including numbers."
        )

    if not any(c in string.punctuation for c in password):
        recommendations.append(
            "Consider including special characters."
        )

    recommendations.append(
        "Enable multi-factor authentication."
    )

    recommendations.append(
        "Avoid common and reused passwords."
    )

    recommendations.append(
        "Use a password manager."
    )

    return recommendations
def security_recommendations(password):

    recommendations = []

    if len(password) < 15:
        recommendations.append(
            "Increase password length."
        )

    if not any(c.isupper() for c in password):
        recommendations.append(
            "Consider uppercase letters."
        )

    if not any(c.isdigit() for c in password):
        recommendations.append(
            "Consider including numbers."
        )

    if not any(c in string.punctuation for c in password):
        recommendations.append(
            "Consider including special characters."
        )

    recommendations.append(
        "Enable multi-factor authentication."
    )

    recommendations.append(
        "Avoid common and reused passwords."
    )

    recommendations.append(
        "Use a password manager."
    )

    return recommendations

results = []

random.seed(42)

for category, password in passwords.items():

    entropy = calculate_entropy(password)

    strength = classify_password(entropy)

    simulation = brute_force_simulation(password)

    estimated_time = estimate_cracking_time(password)

    results.append({
        "Category": category,
        "Password": password,
        "Length": len(password),
        "Entropy": round(entropy, 2),
        "Strength": strength,
        "Attempts": simulation["Attempts"],
        "Cracked": simulation["Cracked"],
        "Attempts to Crack": simulation["Attempts to Crack"],
        "Execution Time": simulation["Execution Time"],
        "Simulation Speed": simulation["Simulation Speed"],
        "Search Space": simulation["Search Space"],
        "Estimated Crack Time": estimated_time
    })

    print("\nPassword:", password)
    print("Entropy:", round(entropy, 2))
    print("Strength:", strength)
    print("Attempts:", simulation["Attempts"])
    print("Cracked:", simulation["Cracked"])

    print("\nSecurity Recommendations:")

    for recommendation in security_recommendations(password):
        print("-", recommendation)

df = pd.DataFrame(results)

print("\nFINAL RESULTS")
print(df.to_string(index=False))

df.to_csv("results.csv", index=False)

print("\nSTATISTICAL ANALYSIS")

print("Total attempts:", df["Attempts"].sum())

print("Average entropy:", df["Entropy"].mean())

print("Maximum entropy:", df["Entropy"].max())

print("Minimum entropy:", df["Entropy"].min())

print("Entropy standard deviation:", df["Entropy"].std())

print("Average simulation speed:",
      df["Simulation Speed"].mean())

print("Percentage of passwords cracked:",
      df["Cracked"].mean() * 100)
plt.figure(figsize=(9, 5))

plt.bar(
    df["Category"],
    df["Entropy"],
    color=["red", "orange", "green"]
)

plt.title("Password Strength and Entropy Analysis")

plt.xlabel("Password Category")

plt.ylabel("Estimated Entropy (bits)")

plt.tight_layout()

plt.savefig("password_analysis.png")

plt.show()