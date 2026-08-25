const API_URL = window.API_BASE_URL;

const taskForm = document.getElementById("taskForm");
const taskInput = document.getElementById("taskInput");
const taskList = document.getElementById("taskList");
const statusText = document.getElementById("status");
const refreshButton = document.getElementById("refreshButton");

// GET all tasks
async function loadTasks() {
    statusText.textContent = "Loading tasks...";

    try {
        const response = await fetch(`${API_URL}/tasks`);
        const data = await response.json();

        taskList.innerHTML = "";

        const tasks = data.tasks || [];

        if (tasks.length === 0) {
            taskList.innerHTML = "<li>No tasks yet.</li>";
        } else {
            tasks.forEach(task => {
                const li = document.createElement("li");

                li.innerHTML = `
                    <span>${task.task || task.title || "Task"}</span>
                    <button onclick="deleteTask('${task.id}')">
                        Delete
                    </button>
                `;

                taskList.appendChild(li);
            });
        }

        statusText.textContent = "Ready";
    } catch (error) {
        console.error(error);
        statusText.textContent = "Could not load tasks.";
    }
}

// POST a new task
taskForm.addEventListener("submit", async (event) => {
    event.preventDefault();

    const task = taskInput.value.trim();

    if (!task) return;

    statusText.textContent = "Adding task...";

    try {
        const response = await fetch(`${API_URL}/tasks`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                title: task
            })
        });

        if (!response.ok) {
            throw new Error("Failed to add task");
        }

        taskInput.value = "";
        statusText.textContent = "Task added.";

        await loadTasks();
    } catch (error) {
        console.error(error);
        statusText.textContent = "Could not add task.";
    }
});

// DELETE a task
async function deleteTask(id) {
    statusText.textContent = "Deleting task...";

    try {
        const response = await fetch(
            `${API_URL}/tasks/${encodeURIComponent(id)}`,
            {
                method: "DELETE"
            }
        );

        if (!response.ok) {
            throw new Error("Failed to delete task");
        }

        statusText.textContent = "Task deleted.";

        await loadTasks();
    } catch (error) {
        console.error(error);
        statusText.textContent = "Could not delete task.";
    }
}

refreshButton.addEventListener("click", loadTasks);

loadTasks();