// ======================== CONFIGURACIÓN ========================
const API_BASE_URL = 'http://localhost:5000/api';

// Datos en memoria
let estudiantes = [];
let libros = [];
let prestamos = [];

// ======================== CONFIGURACIÓN DE ALERTAS ========================
const Toast = Swal.mixin({
    toast: true,
    position: 'top-end',
    showConfirmButton: false,
    timer: 3000,
    timerProgressBar: true,
    didOpen: (toast) => {
        toast.addEventListener('mouseenter', Swal.stopTimer)
        toast.addEventListener('mouseleave', Swal.resumeTimer)
    }
});

// Funciones de alerta
const Alert = {
    success: (title, message) => {
        Toast.fire({
            icon: 'success',
            title: title,
            text: message,
            background: '#10b981',
            color: '#fff'
        });
    },
    error: (title, message) => {
        Toast.fire({
            icon: 'error',
            title: title,
            text: message,
            background: '#ef4444',
            color: '#fff'
        });
    },
    warning: (title, message) => {
        Toast.fire({
            icon: 'warning',
            title: title,
            text: message,
            background: '#f59e0b',
            color: '#fff'
        });
    },
    info: (title, message) => {
        Toast.fire({
            icon: 'info',
            title: title,
            text: message,
            background: '#06b6d4',
            color: '#fff'
        });
    }
};

// ======================== INICIALIZACIÓN ========================
document.addEventListener('DOMContentLoaded', () => {
    console.log('🚀 Aplicación iniciada');
    initializeEventListeners();
    cargarDatos();
});

// ======================== GESTIÓN DE EVENTOS ========================
function initializeEventListeners() {
    // Navegación de tabs
    document.querySelectorAll('[data-tab]').forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const tab = e.target.dataset.tab;
            switchTab(tab);
        });
    });

    // Estudiantes
    document.getElementById('btnNuevoEstudiante').addEventListener('click', mostrarFormEstudiante);
    document.getElementById('btnCancelarEstudiante').addEventListener('click', ocultarFormEstudiante);
    document.getElementById('formEstudiante').addEventListener('submit', guardarEstudiante);

    // Libros
    document.getElementById('btnNuevoLibro').addEventListener('click', mostrarFormLibro);
    document.getElementById('btnCancelarLibro').addEventListener('click', ocultarFormLibro);
    document.getElementById('formLibro').addEventListener('submit', guardarLibro);

    // Préstamos
    document.getElementById('btnNuevoPrestamo').addEventListener('click', mostrarFormPrestamo);
    document.getElementById('btnCancelarPrestamo').addEventListener('click', ocultarFormPrestamo);
    document.getElementById('formPrestamo').addEventListener('submit', guardarPrestamo);
}

// ======================== GESTIÓN DE TABS ========================
function switchTab(tabName) {
    // Ocultar todos los tabs
    document.querySelectorAll('.tab-content').forEach(tab => {
        tab.classList.remove('active');
    });

    // Remover clase active de todos los links
    document.querySelectorAll('[data-tab]').forEach(link => {
        link.classList.remove('active');
    });

    // Mostrar tab seleccionado
    const tab = document.getElementById(tabName);
    if (tab) {
        tab.classList.add('active');
        document.querySelector(`[data-tab="${tabName}"]`).classList.add('active');
    }

    // Recargar datos del tab
    if (tabName === 'prestamos') {
        cargarPrestamos();
    }
}

// ======================== CARGA DE DATOS ========================
async function cargarDatos() {
    try {
        await cargarEstudiantes();
        await cargarLibros();
        await cargarPrestamos();
    } catch (error) {
        console.error('Error al cargar datos:', error);
    }
}

async function cargarEstudiantes() {
    try {
        const response = await fetch(`${API_BASE_URL}/estudiantes`);
        
        if (!response.ok) throw new Error('Error al obtener estudiantes');
        
        const data = await response.json();
        estudiantes = data.estudiantes || [];
        
        renderizarEstudiantes();
        actualizarSelectEstudiantes();
    } catch (error) {
        console.error('Error:', error);
        Alert.error('Error', 'No se pudieron cargar los estudiantes');
    }
}

async function cargarLibros() {
    try {
        const response = await fetch(`${API_BASE_URL}/libros`);
        
        if (!response.ok) throw new Error('Error al obtener libros');
        
        const data = await response.json();
        libros = data.libros || [];
        
        renderizarLibros();
        actualizarSelectLibros();
    } catch (error) {
        console.error('Error:', error);
        Alert.error('Error', 'No se pudieron cargar los libros');
    }
}

async function cargarPrestamos() {
    try {
        const response = await fetch(`${API_BASE_URL}/prestamos`);
        
        if (!response.ok) throw new Error('Error al obtener préstamos');
        
        const data = await response.json();
        prestamos = data.prestamos || [];
        
        renderizarPrestamos();
    } catch (error) {
        console.error('Error:', error);
        Alert.error('Error', 'No se pudieron cargar los préstamos');
    }
}

// ======================== RENDERIZACIÓN: ESTUDIANTES ========================
function renderizarEstudiantes() {
    const tbody = document.getElementById('tbodyEstudiantes');
    
    if (estudiantes.length === 0) {
        tbody.innerHTML = '<tr><td colspan="5" class="text-center">No hay estudiantes registrados</td></tr>';
        return;
    }

    tbody.innerHTML = estudiantes.map(est => {
        const fecha = new Date(est.fecha_registro).toLocaleDateString('es-ES');
        return `
            <tr>
                <td>#${est.id}</td>
                <td><strong>${est.nombre}</strong></td>
                <td>${est.correo}</td>
                <td>${fecha}</td>
                <td>
                    <div class="table-actions">
                        <button class="btn btn-danger" onclick="eliminarEstudiante(${est.id})"><i class="fas fa-trash"></i></button>
                    </div>
                </td>
            </tr>
        `;
    }).join('');
}

function actualizarSelectEstudiantes() {
    const select = document.getElementById('preEstudiante');
    select.innerHTML = '<option value="">-- Seleccionar estudiante --</option>';
    
    estudiantes.forEach(est => {
        const option = document.createElement('option');
        option.value = est.id;
        option.textContent = est.nombre;
        select.appendChild(option);
    });
}

// ======================== RENDERIZACIÓN: LIBROS ========================
function renderizarLibros() {
    const tbody = document.getElementById('tbodyLibros');
    
    if (libros.length === 0) {
        tbody.innerHTML = '<tr><td colspan="6" class="text-center">No hay libros registrados</td></tr>';
        return;
    }

    tbody.innerHTML = libros.map(lib => {
        const badge = lib.disponible 
            ? '<span class="badge badge-success"><i class="fas fa-check"></i> Disponible</span>'
            : '<span class="badge badge-danger"><i class="fas fa-times"></i> No disponible</span>';
        
        return `
            <tr>
                <td>#${lib.id}</td>
                <td><strong>${lib.titulo}</strong></td>
                <td>${lib.autor}</td>
                <td>${lib.isbn}</td>
                <td>${badge}</td>
                <td>
                    <div class="table-actions">
                        <button class="btn btn-danger" onclick="eliminarLibro(${lib.id})"><i class="fas fa-trash"></i></button>
                    </div>
                </td>
            </tr>
        `;
    }).join('');
}

function actualizarSelectLibros() {
    const select = document.getElementById('preLibro');
    select.innerHTML = '<option value="">-- Seleccionar libro disponible --</option>';
    
    libros
        .filter(lib => lib.disponible)
        .forEach(lib => {
            const option = document.createElement('option');
            option.value = lib.id;
            option.textContent = `${lib.titulo} - ${lib.autor}`;
            select.appendChild(option);
        });
}

// ======================== RENDERIZACIÓN: PRÉSTAMOS ========================
function renderizarPrestamos() {
    const tbody = document.getElementById('tbodyPrestamos');
    
    if (prestamos.length === 0) {
        tbody.innerHTML = '<tr><td colspan="7" class="text-center">No hay préstamos registrados</td></tr>';
        return;
    }

    tbody.innerHTML = prestamos.map(prest => {
        const libro = libros.find(l => l.id === prest.libro_id);
        const est = estudiantes.find(e => e.id === prest.estudiante_id);
        const fechaP = new Date(prest.fecha_prestamo).toLocaleDateString('es-ES');
        const fechaD = new Date(prest.fecha_devolucion_esperada).toLocaleDateString('es-ES');
        const fechaDev = prest.fecha_devolucion_real 
            ? new Date(prest.fecha_devolucion_real).toLocaleDateString('es-ES')
            : '--';
        
        let badge = '';
        let btnAccion = '';
        
        if (!prest.activo) {
            badge = '<span class="badge badge-info"><i class="fas fa-check-circle"></i> Devuelto</span>';
        } else if (prest.vencido) {
            badge = '<span class="badge badge-warning"><i class="fas fa-exclamation-triangle"></i> Vencido</span>';
            btnAccion = `<button class="btn btn-warning" onclick="devolverLibro(${prest.libro_id})"><i class="fas fa-undo"></i> Devolver</button>`;
        } else {
            badge = '<span class="badge badge-success"><i class="fas fa-hourglass-half"></i> Activo</span>';
            btnAccion = `<button class="btn btn-success" onclick="devolverLibro(${prest.libro_id})"><i class="fas fa-undo"></i> Devolver</button>`;
        }

        return `
            <tr>
                <td>#${prest.id}</td>
                <td>${est ? est.nombre : 'N/A'}</td>
                <td>${libro ? libro.titulo : 'N/A'}</td>
                <td>${fechaP}</td>
                <td>${fechaDev}</td>
                <td>${badge}</td>
                <td>
                    <div class="table-actions">
                        ${btnAccion}
                    </div>
                </td>
            </tr>
        `;
    }).join('');
}

// ======================== FORMULARIOS: ESTUDIANTES ========================
function mostrarFormEstudiante() {
    document.getElementById('formEstudianteContainer').classList.remove('hidden');
    document.getElementById('formEstudiante').reset();
}

function ocultarFormEstudiante() {
    document.getElementById('formEstudianteContainer').classList.add('hidden');
    document.getElementById('formEstudiante').reset();
}

async function guardarEstudiante(e) {
    e.preventDefault();

    const nombre = document.getElementById('estNombre').value.trim();
    const correo = document.getElementById('estCorreo').value.trim();

    if (!nombre || !correo) {
        Alert.error('Validación', 'Todos los campos son requeridos');
        return;
    }

    try {
        const response = await fetch(`${API_BASE_URL}/estudiantes`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ nombre, correo })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || 'Error al registrar estudiante');
        }

        Alert.success('Éxito', `${nombre} ha sido registrado correctamente`);
        ocultarFormEstudiante();
        await cargarEstudiantes();
    } catch (error) {
        console.error('Error:', error);
        Alert.error('Error', error.message);
    }
}

async function eliminarEstudiante(id) {
    const result = await Swal.fire({
        title: 'Confirmar eliminación',
        text: '¿Está seguro de que desea eliminar este estudiante?',
        icon: 'warning',
        showCancelButton: true,
        confirmButtonColor: '#6B21A8',
        cancelButtonColor: '#6b7280',
        confirmButtonText: 'Sí, eliminar',
        cancelButtonText: 'Cancelar'
    });

    if (!result.isConfirmed) return;

    try {
        const response = await fetch(`${API_BASE_URL}/estudiantes/${id}`, {
            method: 'DELETE'
        });

        if (!response.ok) {
            throw new Error('Error al eliminar estudiante');
        }

        Alert.success('Eliminado', 'El estudiante ha sido eliminado correctamente');
        await cargarEstudiantes();
    } catch (error) {
        console.error('Error:', error);
        Alert.error('Error', error.message);
    }
}

// ======================== FORMULARIOS: LIBROS ========================
function mostrarFormLibro() {
    document.getElementById('formLibroContainer').classList.remove('hidden');
    document.getElementById('formLibro').reset();
}

function ocultarFormLibro() {
    document.getElementById('formLibroContainer').classList.add('hidden');
    document.getElementById('formLibro').reset();
}

async function guardarLibro(e) {
    e.preventDefault();

    const titulo = document.getElementById('libTitulo').value.trim();
    const autor = document.getElementById('libAutor').value.trim();
    const isbn = document.getElementById('libISBN').value.trim();

    if (!titulo || !autor || !isbn) {
        Alert.error('Validación', 'Todos los campos son requeridos');
        return;
    }

    try {
        const response = await fetch(`${API_BASE_URL}/libros`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ titulo, autor, isbn })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || 'Error al registrar libro');
        }

        Alert.success('Éxito', `"${titulo}" ha sido registrado correctamente`);
        ocultarFormLibro();
        await cargarLibros();
    } catch (error) {
        console.error('Error:', error);
        Alert.error('Error', error.message);
    }
}

async function eliminarLibro(id) {
    const result = await Swal.fire({
        title: 'Confirmar eliminación',
        text: '¿Está seguro de que desea eliminar este libro?',
        icon: 'warning',
        showCancelButton: true,
        confirmButtonColor: '#6B21A8',
        cancelButtonColor: '#6b7280',
        confirmButtonText: 'Sí, eliminar',
        cancelButtonText: 'Cancelar'
    });

    if (!result.isConfirmed) return;

    try {
        const response = await fetch(`${API_BASE_URL}/libros/${id}`, {
            method: 'DELETE'
        });

        if (!response.ok) {
            throw new Error('Error al eliminar libro');
        }

        Alert.success('Eliminado', 'El libro ha sido eliminado correctamente');
        await cargarLibros();
    } catch (error) {
        console.error('Error:', error);
        Alert.error('Error', error.message);
    }
}

// ======================== FORMULARIOS: PRÉSTAMOS ========================
function mostrarFormPrestamo() {
    document.getElementById('formPrestamoContainer').classList.remove('hidden');
    document.getElementById('formPrestamo').reset();
}

function ocultarFormPrestamo() {
    document.getElementById('formPrestamoContainer').classList.add('hidden');
    document.getElementById('formPrestamo').reset();
}

async function guardarPrestamo(e) {
    e.preventDefault();

    const estudiante_id = document.getElementById('preEstudiante').value;
    const libro_id = document.getElementById('preLibro').value;

    if (!estudiante_id || !libro_id) {
        Alert.error('Validación', 'Debe seleccionar un estudiante y un libro');
        return;
    }

    try {
        const response = await fetch(`${API_BASE_URL}/prestamos`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ 
                estudiante_id: parseInt(estudiante_id),
                libro_id: parseInt(libro_id)
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || 'Error al realizar préstamo');
        }

        const est = estudiantes.find(e => e.id === parseInt(estudiante_id));
        const lib = libros.find(l => l.id === parseInt(libro_id));

        Alert.success('Éxito', `Préstamo realizado a ${est.nombre}`);
        ocultarFormPrestamo();
        await cargarDatos();
    } catch (error) {
        console.error('Error:', error);
        Alert.error('Error', error.message);
    }
}

async function devolverLibro(libroId) {
    const result = await Swal.fire({
        title: 'Confirmar devolución',
        text: '¿Desea devolver este libro?',
        icon: 'question',
        showCancelButton: true,
        confirmButtonColor: '#6B21A8',
        cancelButtonColor: '#6b7280',
        confirmButtonText: 'Sí, devolver',
        cancelButtonText: 'Cancelar'
    });

    if (!result.isConfirmed) return;

    try {
        const response = await fetch(`${API_BASE_URL}/prestamos/devolver`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ libro_id: libroId })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || 'Error al devolver libro');
        }

        const lib = libros.find(l => l.id === libroId);
        Alert.success('Éxito', `"${lib.titulo}" ha sido devuelto correctamente`);
        await cargarDatos();
    } catch (error) {
        console.error('Error:', error);
        Alert.error('Error', error.message);
    }
}