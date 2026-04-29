from flask import Flask, render_template, request
import random

app = Flask(__name__)

# Kuch sample bios (Aap is list ko mazeed bada kar sakte hain)
bios = {
    "Professional": ["Creative Mind | Tech Enthusiast", "Helping businesses grow 🚀", "Digital Architect"],
    "Cool": ["Born to shine ✨", "Life is short, make it sweet", "Zero regrets."],
    "Funny": ["I’m not lazy, I’m on energy-saving mode", "Professional procrastinator", "Recovering donut addict"]
}

@app.route('/', methods=['GET', 'POST'])
def home():
    generated_bio = ""
    if request.method == 'POST':
        category = request.form.get('category')
        generated_bio = random.choice(bios.get(category, ["Stay Humble"]))
    return render_template('index.html', bio=generated_bio)

if __name__ == '__main__':
    app.run(debug=True)
