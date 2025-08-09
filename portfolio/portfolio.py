portfolio/
│
├── app.py
├── templates/
│   ├── index.html
│   ├── contact.html
│   └── base.html
├── static/
│   └── style.css
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        message = request.form["message"]
        # For now, just display confirmation (you can connect to email later)
        return render_template("contact.html", success=True, name=name)
    return render_template("contact.html", success=False)

if __name__ == "__main__":
    app.run(debug=True)
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>{{ title if title else "Rohini Gupta Portfolio" }}</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='style.css') }}">
</head>
<body>
    <header>
        <h1>Rohini Gupta</h1>
        <nav>
            <a href="/">Home</a>
            <a href="/contact">Contact</a>
        </nav>
    </header>

    <main>
        {% block content %}{% endblock %}
    </main>

    <footer>
        <p>© 2025 Rohini Gupta | <a href="mailto:rohinigupta.glt@gmail.com">Email Me</a></p>
    </footer>
</body>
</html>
{% extends "base.html" %}
{% block content %}

<section>
    <h2>Professional Summary</h2>
    <p>Motivated and detail-oriented postgraduate in Physics with a strong foundation in diverse areas
       from quantum mechanics to astrophysics. Experienced in research, data analytics, and technical simulations.</p>
</section>

<section>
    <h2>Skills</h2>
    <ul>
        <li>Python, HTML, CSS, SQL</li>
        <li>Data Tools: Excel, MS Office</li>
        <li>Soft Skills: Communication, Adaptability, Problem Solving</li>
    </ul>
</section>

<section>
    <h2>Experience & Projects</h2>
    <p><b>Deloitte Australia Technology Job Simulation</b> – Data analysis, stakeholder communication</p>
    <p><b>Tata Group Data Analytics Job Simulation</b> – Insights generation from datasets</p>
    <p><b>Robotics Intern – Udemy</b> – Simulation projects in aerospace robotics</p>
</section>

<section>
    <h2>Education</h2>
    <p>M.Sc. Physics – Vellore Institute of Technology (CGPA: 7.51)</p>
    <p>B.Sc. (Hons) Physics – The Assam Royal Global University (CGPA: 8.61)</p>
</section>

<section>
    <h2>Certifications</h2>
    <ul>
        <li>TCS iON Career Edge – Young Professional</li>
        <li>Rocket Propulsion & Spacecraft Dynamics (Kodacy)</li>
        <li>Astronomy Research with Python (Udemy)</li>
    </ul>
</section>

{% endblock %}
{% extends "base.html" %}
{% block content %}
<h2>Contact Me</h2>

{% if success %}
<p>✅ Thank you {{ name }}, your message has been sent!</p>
{% endif %}

<form method="POST">
    <input type="text" name="name" placeholder="Your Name" required><br>
    <input type="email" name="email" placeholder="Your Email" required><br>
    <textarea name="message" placeholder="Your Message" required></textarea><br>
    <button type="submit">Send</button>
</form>
{% endblock %}
