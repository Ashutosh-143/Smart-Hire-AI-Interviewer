const API_URL = "http://127.0.0.1:8000";

function loadQuestion() {
    fetch(API_URL + "/question")
        .then(response => response.json())
        .then(data => {
            document.getElementById("question").innerText = data.question;
        });
}

function submitAnswer() {
    const text = document.getElementById("answer").value;

    fetch(API_URL + "/evaluate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: text })
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById("result").innerHTML =
            `Fluency: ${data.fluency}/10 <br>
             Confidence: ${data.confidence}/10 <br>
             Content: ${data.content}/10 <br>
             ⭐ Overall Score: ${data.overall_score}/10 <br>
             Feedback: ${data.feedback}`;
    });
}
