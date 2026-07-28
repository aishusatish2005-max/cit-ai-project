# import numpy as np

# a = np.arange(1, 6)

# print("Numbers:", a)
# print("Sum:", np.sum(a))
# print("Mean:", np.mean(a))
# print("Maximum:", np.max(a))
# print("Minimum:", np.min(a))

import pandas as pd
a = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie", "David", "Eva"],
    "Age": [25, 30, 35, 40, 45],
    "City": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"]
})
print(a)

import matplotlib.pyplot as plt

subjects = ["Python", "Java", "C++"]
marks = [90, 80, 85]

plt.bar(subjects, marks)
plt.title("Student Marks")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.show()

import seaborn as sns
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 25, 30]

sns.lineplot(x=x, y=y)
plt.title("Line Plot")
plt.show()

from sklearn.model_selection import train_test_split

X = [[1], [2], [3], [4], [5]]
y = [2, 4, 6, 8, 10]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Training Data:", X_train)
print("Testing Data:", X_test)

import torch

a = torch.tensor([10, 20, 30])
b = torch.tensor([1, 2, 3])

c = a + b
print(c)

from transformers import pipeline
generator = pipeline('text-generation', model='gpt2')
result = generator("artificial intelligence is transforming the world", max_length=50)
print(result[0]['generated_text'])




