from flask import Flask, render_template, request
import google.generativeai as genai
from PIL import Image
from dotenv import load_dotenv
import os

app = Flask(__name__)

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("models/gemini-2.5-flash")

@app.route("/", methods=["GET", "POST"])
def index():
    generated_code = ""
    error = ""

    if request.method == "POST":
        try:
            image = request.files.get("image")

            if not image:
                error = "Please upload an image."
            else:
                img = Image.open(image)

                response = model.generate_content([
                    "You are a frontend developer. Analyze this UI image and generate only clean HTML and CSS code. Do not explain anything.",
                    img
                ])

                generated_code = response.text

        except Exception as e:
            error = str(e)

    return render_template("index.html", code=generated_code, error=error)

if __name__ == "__main__":
    app.run(debug=True)
