const API_BASE_URL = window.location.origin;
let MESSAGES = null;

/**
 * Loads validation and error messages from backend
 * @returns {Promise<Object>} - Object with system messages
 */
async function loadMessages() {
    if (MESSAGES) return MESSAGES;
    
    const response = await fetch(`${API_BASE_URL}/api/messages`);
    
    if (!response.ok) {
        throw new Error('Error loading messages');
    }
    
    MESSAGES = await response.json();
    return MESSAGES;
}

/**
 * Fetches persons from backend API
 * @param {number} quantity - Number of persons to fetch (between 1 and 100)
 * @returns {Promise<Object>} - Object with list of persons
 */
async function getPersons(quantity) {
    await loadMessages();
    
    const response = await fetch(`${API_BASE_URL}/api/personas?cantidad=${quantity}`);
    
    if (!response.ok) {
        const errorData = await response.json();
        throw new Error(errorData.detail || MESSAGES.ERROR_API);
    }

    return await response.json();
}

/**
 * Checks health status of the API
 * @returns {Promise<Object>} - Object with service status
 */
async function checkHealth() {
    const response = await fetch(`${API_BASE_URL}/api/health`);
    
    if (!response.ok) {
        await loadMessages();
        throw new Error(MESSAGES.ERROR_SERVICIO || 'Error checking service status');
    }

    return await response.json();
}

// Example usage on page load
document.addEventListener('DOMContentLoaded', async () => {
    const btnGenerar = document.getElementById('btnGenerar');
    const inputCantidad = document.getElementById('cantidad');
    const listaPersonas = document.getElementById('listaPersonas');
    const loading = document.getElementById('loading');
    const errorDiv = document.getElementById('error');
    const totalPersonas = document.getElementById('totalPersonas');
    const estadisticas = document.getElementById('estadisticas');

    btnGenerar.addEventListener('click', async () => {
        const cantidad = parseInt(inputCantidad.value);
        
        loading.classList.remove('hidden');
        errorDiv.classList.add('hidden');
        btnGenerar.disabled = true;
        listaPersonas.innerHTML = '';

        try {
            const data = await getPersons(cantidad);
            
            // Display persons
            data.personas.forEach(persona => {
                const card = document.createElement('div');
                card.className = 'person-card';
                card.innerHTML = `
                    <div class="person-photo-container">
                        <img src="${persona.fotografia}" alt="${persona.nombre}" class="person-photo">
                    </div>
                    <div class="person-info">
                        <p><strong>Nombre:</strong> ${persona.nombre}</p>
                        <p><strong>Género:</strong> ${persona.genero}</p>
                        <p><strong>Ubicación:</strong> ${persona.ubicacion}</p>
                        <p><strong>Email:</strong> ${persona.correo_electronico}</p>
                        <p><strong>Fecha de nacimiento:</strong> ${persona.fecha_nacimiento}</p>
                    </div>
                `;
                listaPersonas.appendChild(card);
            });

            totalPersonas.textContent = data.total;
            estadisticas.classList.remove('hidden');

        } catch (error) {
            errorDiv.textContent = error.message;
            errorDiv.classList.remove('hidden');
        } finally {
            loading.classList.add('hidden');
            btnGenerar.disabled = false;
        }
    });

    // Load initial data
    btnGenerar.click();
});
