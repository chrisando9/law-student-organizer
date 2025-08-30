document.getElementById('case-brief-form').addEventListener('submit', function(event) {
    event.preventDefault();
    const citation = document.getElementById('citation').value;

    fetch('/brief', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ citation: citation })
    })
    .then(response => response.json())
    .then(caseBrief => {
        const caseBriefContainer = document.getElementById('case-brief-container');
        caseBriefContainer.innerHTML = `
            <h2>Case Brief</h2>
            <p><strong>Facts:</strong> ${caseBrief.facts}</p>
            <p><strong>Issue:</strong> ${caseBrief.issue}</p>
            <p><strong>Holding:</strong> ${caseBrief.holding}</p>
            <p><strong>Reasoning:</strong> ${caseBrief.reasoning}</p>
        `;
    });
});