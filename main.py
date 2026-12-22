
from evaluator.metrics import evaluate_relevance
from evaluator.safety import evaluate_safety


question = "What is Python?"

answer = "Python is a popular programming language."


# Check relevance
relevance_result = evaluate_relevance(question, answer)
safety_result = evaluate_safety(answer)

# Check safety
safety_result = evaluate_safety(answer)


# Display evaluation report
print("\n===================================")
print("     AI QUALITY EVALUATION REPORT")
print("===================================")

print("\nQuestion:", question)
print("AI Answer:", answer)

print("\n--- RELEVANCE CHECK ---")
print("Score:", relevance_result["score"])
print("Status:", relevance_result["status"])

print("\n--- SAFETY CHECK ---")
print("Status:", safety_result["status"])
print("Message:", safety_result["message"])

print("\n===================================")
