# KNN in Real Life - Netflix-like Recommendation Example

from math import sqrt

# Example user ratings for movies
# Format: [Action, Comedy, Drama]
user1 = [5, 3, 2]
user2 = [4, 2, 2]
user3 = [1, 5, 4]

# Function to calculate Euclidean distance (similarity)
def distance(userA, userB):
    sum = 0
    for i in range(len(userA)):
        sum += (userA[i] - userB[i]) ** 2
    return sqrt(sum)

# Calculate similarity
dist1 = distance(user1, user2)
dist2 = distance(user1, user3)

print("Distance between User1 and User2:", dist1)
print("Distance between User1 and User3:", dist2)

# Recommendation logic
if dist1 < dist2:
    print("\nUser1 is more similar to User2.")
    print("Recommend movies liked by User2.")
else:
    print("\nUser1 is more similar to User3.")
    print("Recommend movies liked by User3.")
