def predict_irrigation():
    try:
        soil_moisture = float(input("Enter soil moisture percentage (0-100): "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if not 0 <= soil_moisture <= 100:
        print("Soil moisture must be between 0 and 100.")
        return

    threshold = 40.0

    print(f"Soil moisture: {soil_moisture:.1f}%")
    if soil_moisture < threshold:
        print("Recommendation: Irrigation is required.")
    else:
        print("Recommendation: Irrigation is not required right now.")


if __name__ == "__main__":
    predict_irrigation()
