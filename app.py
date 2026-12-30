
from flask import Flask, request, render_template_string

app = Flask(__name__)

html = """
<h1>My Marks Calculator</h1>

<form method="POST">
    <input name="name" placeholder="Student Name" required><br><br>
    <input name="roll" placeholder="Roll Number" required><br><br>

    {% for i in range(1,6) %}
    <input type="number" name="m{{i}}"
    placeholder="Subject {{i}} Marks"
    min="0" max="100" required><br><br>
    {% endfor %}

    <button type="submit">Calculate Result</button>
</form>

{% if result %}
<h2>Student Result</h2>
<p>Name: {{result.name}}</p>
<p>Roll No: {{result.roll}}</p>
<p>Total Marks: {{result.total}} / 500</p>
<p>Percentage: {{result.percentage}}%</p>
<p>Grade: {{result.grade}}</p>
<p>Result: {{result.status}}</p>
{% endif %}
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        name = request.form["name"]
        roll = request.form["roll"]
        marks = [int(request.form[f"m{i}"]) for i in range(1, 6)]

        total = sum(marks)
        percentage = total / 500 * 100

        if total >= 450:
            grade = "A+"
        elif total >= 400:
            grade = "A"
        elif total >= 350:
            grade = "B+"
        elif total >= 300:
            grade = "B"
        elif total >= 250:
            grade = "C+"
        elif total >= 200:
            grade = "C"
        elif total >= 165:
            grade = "D"
        else:
            grade = "F"

        status = "Pass" if percentage >= 33 else "Fail"

        result = {
            "name": name,
            "roll": roll,
            "total": total,
            "percentage": round(percentage, 2),
            "grade": grade,
            "status": status
        }

    return render_template_string(html, result=result)

if __name__ == "__main__":
    app.run()
