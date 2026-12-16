<template>

    <footer class="footer">

        <div class="identidad">

            <h3>Departamento de Alumnos</h3>

            <p>
                Complejo Universitario Regional
                Zona Atlántica y Sur
            </p>

            <p>Universidad Nacional del Comahue</p>

        </div>

        <div class="informacion">

            <p>
                Sistema de Gestión de Turnos
            </p>

            <p>
                Viedma, Río Negro, Argentina
            </p>

            <p>
                Proyecto académico · {{ anioActual }}
            </p>

        </div>

    </footer>

</template>

<script setup>

const anioActual = new Date().getFullYear()

</script>

<style scoped>

.footer {
    display: flex;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 30px;
    background-color: var(--azul-oscuro);
    color: white;
    padding: 35px 8%;
}

.footer h3 {
    font-size: 17px;
    margin: 0 0 15px;
}

.footer p {
    color: #dbeafe;
    font-size: 13px;
    line-height: 1.6;
    margin: 5px 0;
}

.informacion {
    text-align: right;
}

@media (max-width: 600px) {

    .footer {
        flex-direction: column;
        text-align: center;
        padding: 30px 20px;
    }

    .informacion {
        text-align: center;
    }

}

</style>