const BASE_URL = "http://127.0.0.1:5000/api/v1";


// Show Success/Error Messages
function showMessage(message) {
    const box = document.getElementById("message");

    box.style.display = "block";
    box.innerText = message;

    setTimeout(() => {
        box.style.display = "none";
    }, 3000);
}


// Register User
async function register() {

    const data = {
        name: document.getElementById("registerName").value,
        email: document.getElementById("registerEmail").value,
        password: document.getElementById("registerPassword").value
    };

    const response = await fetch(
        `${BASE_URL}/auth/register`,
        {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        }
    );

    const result = await response.json();

    showMessage(result.message);
}


// Login User
async function login() {

    const data = {
        email: document.getElementById("loginEmail").value,
        password: document.getElementById("loginPassword").value
    };


    const response = await fetch(
        `${BASE_URL}/auth/login`,
        {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        }
    );


    const result = await response.json();


    if(result.success) {

        localStorage.setItem(
            "token",
            result.data.token
        );

        showMessage("Login successful!");
    }

    else {

        showMessage(result.message);
    }
}


// Create Task
async function createTask() {

    const token = localStorage.getItem("token");


    const data = {
        title: document.getElementById("taskTitle").value,
        description: document.getElementById("taskDescription").value
    };


    const response = await fetch(
        `${BASE_URL}/tasks/`,
        {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "Authorization": `Bearer ${token}`
            },
            body: JSON.stringify(data)
        }
    );


    const result = await response.json();

    showMessage(result.message);

    loadTasks();
}


// Get All Tasks
async function loadTasks() {

    const token = localStorage.getItem("token");


    const response = await fetch(
        `${BASE_URL}/tasks/`,
        {
            headers: {
                "Authorization": `Bearer ${token}`
            }
        }
    );


    const result = await response.json();


    const container =
        document.getElementById("taskList");


    container.innerHTML = "";


    result.data.tasks.forEach(task => {


        container.innerHTML += `

        <div class="task">

            <h3>${task.title}</h3>

            <p>${task.description}</p>

            <p>Status: ${task.status}</p>


            <button onclick="deleteTask(${task.id})">
                Delete
            </button>


        </div>

        `;

    });

}


// Delete Task
async function deleteTask(id) {


    const token =
        localStorage.getItem("token");


    const response = await fetch(
        `${BASE_URL}/tasks/${id}`,
        {
            method: "DELETE",

            headers: {

                "Authorization":
                    `Bearer ${token}`

            }
        }
    );


    const result =
        await response.json();


    showMessage(result.message);


    loadTasks();

}