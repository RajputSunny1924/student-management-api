// -------------------------
// SHOW/HIDE SECTIONS
// -------------------------

function showSection(sectionId) {
  const sections = document.querySelectorAll(".section");

  sections.forEach((section) => {
    section.style.display = "none";
  });

  document.getElementById(sectionId).style.display = "block";
}

// -------------------------
// ADD STUDENT
// -------------------------

async function addStudent() {
  const name = document.getElementById("name").value;
  const age = document.getElementById("age").value;
  const course = document.getElementById("course").value;
  const marks = document.getElementById("marks").value;

  if (name === "" || age === "" || course === "" || marks === "") {
    alert("Fill all fields");
    return;
  }

  const response = await fetch("/students", {
    method: "POST",

    headers: {
      "Content-Type": "application/json",
    },

    body: JSON.stringify({
      name: name,
      age: Number(age),
      course: course,
      marks: Number(marks),
    }),
  });

  const data = await response.json();

  alert(data.message);

  document.getElementById("name").value = "";
  document.getElementById("age").value = "";
  document.getElementById("course").value = "";
  document.getElementById("marks").value = "";
}

// -------------------------
// VIEW STUDENTS
// -------------------------

async function viewStudents() {
  const response = await fetch("/students");

  const students = await response.json();

  const table = document.getElementById("studentTable");

  table.innerHTML = "";

  students.forEach((student) => {
    table.innerHTML += `
        <tr>

            <td>${student.id}</td>

            <td>${student.name}</td>

            <td>${student.age}</td>

            <td>${student.course}</td>

            <td>${student.marks}</td>

        </tr>
        `;
  });
}

// -------------------------
// SEARCH STUDENT
// -------------------------

async function searchStudent() {
  const id = document.getElementById("searchId").value;

  if (id === "") {
    alert("Enter Student ID");

    return;
  }

  const response = await fetch(`/students/${id}`);

  const result = document.getElementById("searchResult");

  if (response.status === 404) {
    result.innerHTML = "<h3>Student Not Found</h3>";

    return;
  }

  const student = await response.json();

  result.innerHTML = `

        <h3>Student Found</h3>

        <p><b>ID :</b> ${student[0]}</p>

        <p><b>Name :</b> ${student[1]}</p>

        <p><b>Age :</b> ${student[2]}</p>

        <p><b>Course :</b> ${student[3]}</p>

        <p><b>Marks :</b> ${student[4]}</p>

    `;
}

// -------------------------
// UPDATE STUDENT
// -------------------------

async function updateStudent() {
  const id = document.getElementById("updateId").value;

  const name = document.getElementById("updateName").value;

  const age = document.getElementById("updateAge").value;

  const course = document.getElementById("updateCourse").value;

  const marks = document.getElementById("updateMarks").value;

  if (id === "" || name === "" || age === "" || course === "" || marks === "") {
    alert("Fill all fields");

    return;
  }

  const response = await fetch(`/students/${id}`, {
    method: "PUT",

    headers: {
      "Content-Type": "application/json",
    },

    body: JSON.stringify({
      name: name,
      age: Number(age),
      course: course,
      marks: Number(marks),
    }),
  });

  const data = await response.json();

  alert(data.message);

  document.getElementById("updateId").value = "";
  document.getElementById("updateName").value = "";
  document.getElementById("updateAge").value = "";
  document.getElementById("updateCourse").value = "";
  document.getElementById("updateMarks").value = "";

  viewStudents();
}

// -------------------------
// DELETE STUDENT
// -------------------------

async function deleteStudent() {
  const id = document.getElementById("deleteId").value;

  if (id === "") {
    alert("Enter Student ID");

    return;
  }

  const response = await fetch(`/students/${id}`, {
    method: "DELETE",
  });

  const data = await response.json();

  alert(data.message);

  document.getElementById("deleteId").value = "";

  viewStudents();
}

// -------------------------
// LOAD TABLE
// -------------------------

window.onload = function () {
  viewStudents();
};

// Enter key se next input par focus

const inputs = document.querySelectorAll("input");

inputs.forEach((input, index) => {
  input.addEventListener("keydown", function (event) {
    if (event.key === "Enter") {
      event.preventDefault();

      if (index + 1 < inputs.length) {
        inputs[index + 1].focus();
      }
    }
  });
});
