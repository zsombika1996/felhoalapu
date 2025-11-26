
const apiUrl = "http://localhost:8000";

// Populate courses dropdown
fetch(`${apiUrl}/courses`)
    .then(res => res.json())
    .then(courses => {
        const select = document.getElementById("courseSelect");
        courses.forEach(c => {
            const option = document.createElement("option");
            option.value = c.Id;
            option.text = c.Name;
            select.add(option);
        });
    });

// Load feedbacks
function loadFeedbacks() {
    fetch(`${apiUrl}/feedbacks`)
        .then(res => res.json())
        .then(data => {
            const list = document.getElementById("feedbackList");
            list.innerHTML = "";
            data.forEach(f => {
                const li = document.createElement("li");
                li.textContent = `${f.student.Name} rated ${f.course.Name} ${f.Rating}/5 - ${f.Comments}`;
                list.appendChild(li);
            });
        });
}

// Submit feedback
document.getElementById("submitBtn").addEventListener("click", () => {
    const feedback = {
        StudentId: 1, // Always Alice for demo
        CourseId: parseInt(document.getElementById("courseSelect").value),
        Rating: parseInt(document.getElementById("rating").value),
        Comments: document.getElementById("comments").value
    };

    fetch(`${apiUrl}/feedbacks`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(feedback)
    })
    .then(res => res.json())
    .then(() => {
        loadFeedbacks();
        document.getElementById("comments").value = "";
    });
});

loadFeedbacks();
