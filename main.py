from pyscript import document

def calculate_average(event=None):
    # Get the input values from the user
    score1 = document.getElementById("score1").value
    score2 = document.getElementById("score2").value

    try:
        # Convert inputs to numbers
        score1 = float(score1)
        score2 = float(score2)

        # Check if scores are within the valid range
        if score1 < 0 or score1 > 100 or score2 < 0 or score2 > 100:
            document.getElementById("result").innerText = (
                "Please enter scores between 0 and 100 only."
            )
            return

        # Calculate the average
        average = (score1 + score2) / 2

        # Use conditional statements to determine performance
        if average >= 75:
            remark = "You Passed!"
        else:
            remark = "You Failed, Try harder next time!"

        # Display the final result
        document.getElementById("result").innerText = (
            f"Average: {average:.2f} — {remark}"
        )

    # Handles cases where input is wrong
    except ValueError:
        document.getElementById("result").innerText = (
            "Invalid input. Please enter positive values."
        )
