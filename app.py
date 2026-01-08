from flask import Flask, render_template, request, jsonify
import os
import openai
from dotenv import load_dotenv

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Authentication
openai.api_key = OPENAI_API_KEY

# Flash initialization
app = Flask(__name__)

@app.route("/")
def index():
  return render_template("index.html")

@app.route("/generate/<prompt>")
def generate(prompt): 
  print("Prompt:", prompt)
  response = openai.Image.create(
    prompt=prompt,
    n=1,
    size="1024x1024"
  )
  print(response)
  return jsonify(response)

app.run(host='0.0.0.0', debug=True, port=8080)      


