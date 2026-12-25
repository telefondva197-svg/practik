const API = "/api/tasks";
const form = document.querySelector("#task-form");
const list = document.querySelector("#task-list");
const message = document.querySelector("#message");
let editingId = null;
let editingCompleted = false;
let searchTimer = null;

async function request(url, options = {}) {
  const response = await fetch(url, options);
  if (!response.ok) {
    let detail = "Ошибка запроса";
    try { const error = await response.json(); detail = error.detail || detail; } catch {}
    throw new Error(typeof detail === "string" ? detail : "Проверьте введённые данные");
  }
  if (response.status === 204) return null;
  return response.json();
}

function queryString() {
  const params = new URLSearchParams();
  const status = document.querySelector("#status-filter").value;
  const priority = document.querySelector("#priority-filter").value;
  const q = document.querySelector("#search").value.trim();
  if (status !== "") params.set("completed", status);
  if (priority) params.set("priority", priority);
  if (q) params.set("q", q);
  return params.toString();
}

function makeButton(label, className, handler) {
  const button = document.createElement("button");
  button.type = "button";
  button.textContent = label;
  if (className) button.className = className;
  button.addEventListener("click", handler);
  return button;
}

function renderTasks(tasks) {
  list.replaceChildren();
  if (!tasks.length) {
    const empty = document.createElement("div");
    empty.className = "empty";
    empty.textContent = "Задач не найдено. Измени фильтр или добавь новую!";
    list.append(empty);
    return;
  }
  for (const task of tasks) {
    const card = document.createElement("article");
    card.className = "task-card" + (task.completed ? " done" : "");
    const title = document.createElement("h3");
    title.textContent = task.title;
    const desc = document.createElement("p");
    desc.textContent = task.description || "Без описания";
    const meta = document.createElement("div");
    meta.className = "task-meta";
    const priority = document.createElement("span");
    priority.className = `pill ${task.priority}`;
    priority.textContent = `Приоритет: ${{low:"низкий",medium:"обычный",high:"высокий"}[task.priority]}`;
    const status = document.createElement("span");
    status.className = "pill";
    status.textContent = task.completed ? "Выполнено" : "В работе";
    meta.append(priority, status, document.createTextNode(`ID: ${task.id}`));
    const actions = document.createElement("div");
    actions.className = "actions";
    actions.append(
      makeButton(task.completed ? "Вернуть в работу" : "Выполнено", "secondary", async () => {
        await updateTask(task, {completed: !task.completed});
      }),
      makeButton("Редактировать", "secondary", () => beginEdit(task)),
      makeButton("Удалить", "delete", async () => {
        if (!confirm(`Удалить задачу «${task.title}»?`)) return;
        try { await request(`${API}/${task.id}`, {method:"DELETE"}); await loadTasks(); message.textContent = "Задача удалена"; }
        catch (error) { message.textContent = error.message; }
      })
    );
    card.append(title, desc, meta, actions);
    list.append(card);
  }
}

async function updateTask(task, changes = {}) {
  const data = {
    title: task.title, description: task.description,
    priority: task.priority, completed: task.completed, ...changes
  };
  try {
    await request(`${API}/${task.id}`, {
      method:"PUT", headers:{"Content-Type":"application/json"}, body:JSON.stringify(data)
    });
    await loadTasks();
    message.textContent = "Изменения сохранены";
  } catch (error) { message.textContent = error.message; }
}

function beginEdit(task) {
  editingId = task.id;
  editingCompleted = task.completed;
  document.querySelector("#title").value = task.title;
  document.querySelector("#description").value = task.description;
  document.querySelector("#priority").value = task.priority;
  document.querySelector("#form-heading").textContent = "Редактирование задачи";
  document.querySelector("#submit-button").textContent = "Сохранить";
  document.querySelector("#cancel-edit").classList.remove("hidden");
  window.scrollTo({top:0, behavior:"smooth"});
}

function resetForm() {
  editingId = null;
  editingCompleted = false;
  form.reset();
  document.querySelector("#form-heading").textContent = "Новая задача";
  document.querySelector("#submit-button").textContent = "Добавить задачу";
  document.querySelector("#cancel-edit").classList.add("hidden");
}

async function loadStats() {
  try {
    const stats = await request("/api/stats");
    document.querySelector("#total-count").textContent = stats.total;
    document.querySelector("#done-count").textContent = stats.completed;
    document.querySelector("#pending-count").textContent = stats.pending;
  } catch (error) { message.textContent = error.message; }
}

async function loadTasks() {
  try {
    const tasks = await request(`${API}?${queryString()}`);
    renderTasks(tasks);
    message.textContent = `Показано задач: ${tasks.length}`;
    await loadStats();
  } catch (error) { message.textContent = error.message; }
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const data = {
    title: document.querySelector("#title").value.trim(),
    description: document.querySelector("#description").value.trim(),
    priority: document.querySelector("#priority").value
  };
  try {
    if (editingId !== null) {
      await request(`${API}/${editingId}`, {
        method:"PUT", headers:{"Content-Type":"application/json"},
        body:JSON.stringify({...data, completed: editingCompleted})
      });
      message.textContent = "Задача обновлена";
    } else {
      await request(API, {method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify(data)});
      message.textContent = "Задача добавлена";
    }
    resetForm();
    await loadTasks();
  } catch (error) { message.textContent = error.message; }
});

document.querySelector("#cancel-edit").addEventListener("click", resetForm);
document.querySelector("#refresh").addEventListener("click", loadTasks);
for (const id of ["#status-filter", "#priority-filter"]) {
  document.querySelector(id).addEventListener("change", loadTasks);
}
document.querySelector("#search").addEventListener("input", () => {
  clearTimeout(searchTimer);
  searchTimer = setTimeout(loadTasks, 250);
});
loadTasks();
