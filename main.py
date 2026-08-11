#!/usr/bin/env python3

from sklearn.linear_model import LinearRegression


def main():
    # Training data
    # X = hours studied
    # y = exam score
    X = [[1], [2], [3], [4], [5], [6], [7], [8]]
    y = [45, 50, 55, 60, 65, 70, 75, 80]

    # Create the machine learning model
    model = LinearRegression()

    # Train the model using the training data
    model.fit(X, y)

    # Predict the score for a student who studied for 6.5 hours
    hours_studied = [[6.5]]
    predicted_score = model.predict(hours_studied)

    # Display the result
    print("Simple Machine Learning Example")
    print("--------------------------------")
    print(f"Hours studied: {hours_studied[0][0]}")
    print(f"Predicted exam score: {predicted_score[0]:.2f}%")


if __name__ == "__main__":
    main()
