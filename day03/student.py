import numpy as np
maths = int(input("Enter your maths score: "))
physics = int(input("Enter your physics score: "))
python = int(input("Enter your python score: "))
machine_learning = int(input("Enter your machine learning score: "))
scores = {
    "maths": maths,
    "physics": physics,
    "python": python,
    "machine_learning": machine_learning,
}
average = sum(scores.values()) / len(scores)
highest_score = max(scores, key=scores.get)
lowest_score = min(scores, key=scores.get)
highest_score_value = scores[highest_score]
lowest_score_value = scores[lowest_score]
has_passed = all(score >= 40 for score in scores.values())
print(f"Average score: {average}")
print(f"Highest score: {highest_score} with {highest_score_value}")
print(f"Lowest score: {lowest_score} with {lowest_score_value}")
print(f"Has passed: {has_passed}\n======================================================")

scores_array=np.array(list(scores.values()))
print(f"mean: {np.mean(scores_array)}")
print(f"median: {np.median(scores_array)}")
print(f"std: {np.std(scores_array)}")
