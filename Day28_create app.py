from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<form method="post">
    Name: <input name="name">
    <input type="submit" value="Submit">
</form>

{% if name %}
    <h3>Hello {{ name }}!</h3>
{% endif %}
"""

@app.route("/", methods=["GET", "POST"])
def home():
    name = None
    if request.method == "POST":
        name = request.form.get("name")
    return render_template_string(HTML, name=name)

if __name__ == "__main__":
    app.run(debug=True)
