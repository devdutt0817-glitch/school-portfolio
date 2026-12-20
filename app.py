from flask import Flask, render_template

app = Flask(__name__, template_folder='template')

milestones = [
    {
        "class": "Class 8th",
        "title": "The Pause Year (2020-21)",
        "desc": """Class 8th (2020-21) felt like life had hit the pause button. Instead of packing bags and rushing to school in uniform, it was all about online classes, home routines, and unexpected free time."""
    },
    {
        "class": "Class 9th",
        "title": "Back to Campus & First Code",
        "desc": """Offline classes resumed, reuniting with friends, school games, Olympiads, inter-school events, and starting out with HTML."""
    },
    {
        "class": "Class 10th",
        "title": "Boards (84%) & Atal Tinkering Lab",
        "desc": """Cleared CBSE Class 10th boards with 84%, explored AI and Arduino Uno in the Atal Tinkering Lab, and competed in a battlebot competition."""
    },
    {
        "class": "Class 11th",
        "title": "PCM, Hosting & Python",
        "desc": """Chose PCM to keep options open, focused on hosting, anchoring, public speaking, events, scholar awards, and started learning Python."""
    },
    {
        "class": "Class 12th",
        "title": "Boards (80%), JEE & Web Dev",
        "desc": """Balanced boards and JEE preparation while learning Python, MySQL, and exploring web development."""
    }
]

@app.route('/')
def home():
    return render_template('index.html', name="Devdutt Sharma", milestones=milestones)

if __name__ == '__main__':
    app.run(debug=True)
