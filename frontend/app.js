// Bloque 1: Configuración y "ganchos" del DOM

const API_URL = "https://gastoflash-api.onrender.com";

// Secciones
const authSection = document.getElementById("auth-section")
const appSection = document.getElementById("app-section")

// Tabs
const tabLogin = document.getElementById("tab-login")
const tabRegister = document.getElementById("tab-register")

// Formularios.
const loginForm = document.getElementById("login-form")
const registerForm = document.getElementById("register-form")
const expenseForm = document.getElementById("expense-form")

// Mensajes y totales
const authMessage = document.getElementById("auth-message")
const totalAmount = document.getElementById("total-amount")
const expenseList = document.getElementById("expense-list")
const logOutBtn = document.getElementById("logout-btn")

// Bloque 2: Cambiar entre Tabs (Login / Registrarse)
tabLogin.addEventListener("click", () => {
    tabLogin.classList.add("active");
    tabRegister.classList.remove("active");
    loginForm.classList.remove("hidden");
    registerForm.classList.add("hidden");
    authMessage.textContent = "";
});

tabRegister.addEventListener("click", () => {
    tabRegister.classList.add("active");
    tabLogin.classList.remove("active");
    registerForm.classList.remove("hidden");
    loginForm.classList.add("hidden");
    authMessage.textContent = "";
});

function showApp() {
    authSection.classList.add("hidden");
    appSection.classList.remove("hidden");
    read_expenses();
}

function showAuth() {
    appSection.classList.add("hidden");
    authSection.classList.remove("hidden");
    localStorage.removeItem("token");
}

logOutBtn.addEventListener("click", showAuth);

// Bloque 3: Conexión con FastAPI (fetch).
registerForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const nombre = document.getElementById("register-name").value;
    const correo = document.getElementById("register-email").value;
    const clave = document.getElementById("register-password").value;

    const response = await fetch(`${API_URL}/auth/register`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({name: nombre,email: correo, password: clave}),
  });

  const data = await response.json();
  if (response.ok) {
    console.log("Registrado con éxito:", data);
    authMessage.textContent = "Cuenta creada ya puedes iniciar sesión.";
    registerForm.reset();
  } else {
    console.log("Error:", data.detail);
    authMessage.textContent = data.detail || "No se pudo regisrar.";
  }
});

// LoginForm
loginForm.addEventListener("submit", async (e) => {
  e.preventDefault();

  const correo = document.getElementById("login-email").value;
  const clave = document.getElementById("login-password").value;

  // Empaquetamos como formulario (NO como JSON.stringify)
  const formData = new URLSearchParams();
  formData.append("username", correo);
  formData.append("password", clave);

  try {
  const response = await fetch(`${API_URL}/auth/login`, {
    method: "POST",
    body: formData,
  });

  const data = await response.json();
  if (response.ok) {
    localStorage.setItem("token", data.access_token);
    console.log("Sesión iniciada, token guardado");
    showApp();
  } else {
    console.log("Error de login:", data.detail);
    authMessage.textContent = data.detail || "Correo o contraseña incorrecta";
  }
    } catch (error) {
    console.log("¡Error!", error);
    authMessage.textContent = "Error de conexión con el servidor";
    }
});

// Bloque 3 loadexpenses().
async function read_expenses() {
    const token = localStorage.getItem("token")
    try {
        const response = await fetch(`${API_URL}/expenses/`, {
            headers: {
                Authorization: `Bearer ${token}`,
            },
        });
        if (response.status === 401){
            // Si el token expiró o es inválido, limpiamos y regresamos al login
            localStorage.removeItem("token");
            showAuth();
            return;
        }
        const letExpenses = await response.json();
        expenseList.innerHTML = "";
        let total = 0;
        
        letExpenses.forEach((letExpense) => {
            total += Number(letExpense.monto);

            const li = document.createElement("li");
            li.innerHTML = `
            <span>${letExpense.descripcion} - ${letExpense.monto} $</span>
            <button onclick="deleteExpense(${letExpense.id})">Eliminar</button>
            `;
            expenseList.appendChild(li);
        });
        totalAmount.textContent = total.toFixed(2);
    } catch (error) {
        console.log("Error al cargar", error)
    }
}

// Bloque Delete.
async function deleteExpense(id) {
    const token = localStorage.getItem("token");
    try {
        const response = await fetch(`${API_URL}/expenses/${id}`, {
            method: "DELETE",
            headers: {
                Authorization: `Bearer ${token}`,
            },
        });

        if (response.ok) {
            read_expenses();
        }
    } catch (error) {
        console.log("Error al borrar.", error)
    }
}

// ExpenseForm (POST)
// ExpenseForm (POST)
expenseForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  const token = localStorage.getItem("token");

const expenseCategory = document.getElementById("expense-category").value;
const amount = Number(document.getElementById("expense-amount").value);
const expenseDescription = document.getElementById("expense-description").value;
const expenseDate = document.getElementById("expense-date").value;

  try {
    const response = await fetch(`${API_URL}/expenses/`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify({
        monto: amount,
        categoria: expenseCategory,
        descripcion: expenseDescription,
        fecha: expenseDate,
      }),
    });

    if (response.ok) {
      expenseForm.reset();
      read_expenses();
    }
  } catch (error) {
    console.log("Error al cargar", error);
  }
});