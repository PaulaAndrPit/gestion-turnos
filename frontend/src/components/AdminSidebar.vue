<template>

    <aside class="sidebar">

        <h2>Administración</h2>

        <p class="subtitulo">
            Departamento de Alumnos
        </p>

        <nav>

            <RouterLink to="/admin">
                Panel principal
            </RouterLink>

            <RouterLink to="/admin/carreras">
                Carreras
            </RouterLink>

            <RouterLink to="/admin/disponibilidades">
                Disponibilidades
            </RouterLink>

            <RouterLink to="/admin/turnos">
                Turnos
            </RouterLink>

            <RouterLink to="/admin/usuarios">
                Usuarios
            </RouterLink>

            <hr>

            <RouterLink to="/perfil">
                Mi perfil
            </RouterLink>

        </nav>

    </aside>

</template>


<style scoped>

.sidebar {
    width: 240px;
    flex-shrink: 0;
    background-color: #123b58;
    color: white;
    padding: 25px 15px;
    box-sizing: border-box;
}

h2 {
    font-size: 21px;
    margin-top: 0;
    margin-bottom: 5px;
}

.subtitulo {
    font-size: 13px;
    color: #d1e3ef;
    margin-bottom: 30px;
}

nav {
    display: flex;
    flex-direction: column;
    gap: 8px;
}

a {
    display: block;
    color: white;
    text-decoration: none;
    padding: 13px 15px;
    border-radius: 5px;
    transition: background-color 0.2s;
}

a:hover {
    background-color: #245c83;
}

.router-link-exact-active {
    background-color: #3679a5;
    font-weight: bold;
}

hr {
    width: 100%;
    border: none;
    border-top: 1px solid #52758e;
    margin: 15px 0;
}

@media (max-width: 768px) {

    .sidebar {
        width: 100%;
    }

    nav {
        flex-direction: row;
        flex-wrap: wrap;
    }

    hr {
        display: none;
    }

}

</style>