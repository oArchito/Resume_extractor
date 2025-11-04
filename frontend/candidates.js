async function fetchCandidates() {
  const res = await fetch("http://127.0.0.1:8000/candidates");
  const data = await res.json();

  let table = "<h2>Uploaded Candidates</h2><table border='1' cellpadding='6'>";
  table += "<tr><th>Name</th><th>Email</th><th>Skills</th><th>Experience</th></tr>";

  data.forEach(c => {
    table += `
      <tr>
        <td>${c.name}</td>
        <td>${c.email}</td>
        <td>${c.skills.join(", ")}</td>
        <td>${c.experience} years</td>
      </tr>
    `;
  });

  table += "</table>";
  document.body.innerHTML += table;
}

fetchCandidates();
