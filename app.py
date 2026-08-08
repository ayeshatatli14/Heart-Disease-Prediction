from flask import Flask, request, render_template
from src.Heart.pipeline.Prediction_pipeline import CustomData, PredictPipeline

app = Flask(__name__)

# Define the home route
@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        try:
            # Validate and convert form data to CustomData object
            data = CustomData(
                age=int(request.form.get("age")),
                sex=int(request.form.get("sex")),
                cp=int(request.form.get("cp")),
                trestbps=int(request.form.get("trestbps")),
                chol=int(request.form.get("chol")),
                fbs=int(request.form.get("fbs")),
                restecg=int(request.form.get("restecg")),
                thalach=int(request.form.get("thalach")),
                exang=int(request.form.get("exang")),
                oldpeak=float(request.form.get("oldpeak")),
                slope=int(request.form.get("slope")),
                ca=int(request.form.get("ca")),
                thal=int(request.form.get("thal"))
            )

            final_data = data.get_data_as_dataframe()
            # Make prediction
            predict_pipeline = PredictPipeline()
            pred = predict_pipeline.predict(final_data)
            result = round(pred[0], 2)
            return render_template("result.html", final_result=result)

        except Exception as e:
            # Handle exceptions gracefully
            error_message = f"Error during prediction: {str(e)}"
            return render_template("error.html", error_message=error_message)

    else:
        # Render the initial page
        return render_template("index.html")

# Execution begins
if __name__ == '__main__':
    app.run(host="0.0.0.0", port=8080, debug=True)
