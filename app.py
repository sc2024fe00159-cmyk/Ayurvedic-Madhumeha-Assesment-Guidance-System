from flask import Flask, render_template, request
from openai import OpenAI

app = Flask(**name**)
client = OpenAI(api_key="sk-xxxxxxxxxxxx")   # 🔴 put your key here

@app.route('/chatbot')
def chatbot():
return render_template('chatbot.html')

@app.route('/ask', methods=['POST'])
def ask():
user_msg = request.form['message']

```
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "You are an Ayurvedic assistant for Madhumeha (diabetes). Give simple, safe, patient-friendly advice."},
        {"role": "user", "content": user_msg}
    ]
)

reply = response.choices[0].message.content
return reply
```

if **name** == "**main**":
app.run(debug=True)
