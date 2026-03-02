import numpy as np

# Define vectors for occupations, hobbies, and salary
word_vectors = {
    "doctor": np.array([0.9, 0.1, 1.0]),  # High salary, low hobby socioeconomic impact
    "teacher": np.array([0.7, 0.2, 0.7]),
    "skateboarding": np.array([0.1, 0.8, 0.3]),  # Low salary, high hobby socioeconomic impact
    "painter": np.array([0.4, 0.6, 0.5]),
}

def compute_salary(occupation: str, hobby: str):
    """
    Compute the salary dimension based on the dot product of occupation and hobby vectors.

    Args:
        occupation (str): Occupation word.
        hobby (str): Hobby word.

    Returns:
        float: Computed salary value.
    """
    # Ensure the words exist in the dictionary
    if occupation not in word_vectors or hobby not in word_vectors:
        raise ValueError("Both occupation and hobby must exist in the word vector dictionary.")

    # Extract vectors for the occupation and hobby
    occupation_vector = word_vectors[occupation]
    hobby_vector = word_vectors[hobby]

    # Compute the dot product of occupation and hobby
    dot_product = np.dot(occupation_vector[:2], hobby_vector[:2])

    # Adjust the salary dimension by incorporating the dot product
    salary = word_vectors[occupation][2] * dot_product

    return salary

# Example usage
if __name__ == "__main__":
    occupation = "doctor"
    hobby = "doctor"
    result = compute_salary(occupation, hobby)
    print(f"The salary dimension for {occupation} and {hobby} is: {result:.2f}")
