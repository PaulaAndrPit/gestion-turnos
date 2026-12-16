export function obtenerFechaHoraActual() {

    const formato = new Intl.DateTimeFormat('sv-SE', {

        timeZone: 'America/Argentina/Buenos_Aires',

        year: 'numeric',
        month: '2-digit',
        day: '2-digit',

        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit',

        hourCycle: 'h23'

    })

    return formato.format(new Date()).replace(' ', 'T')

}


export function obtenerFechaActual() {

    return obtenerFechaHoraActual().split('T')[0]

}


export function formatearFecha(fecha) {

    if (!fecha) {

        return ''

    }

    const [anio, mes, dia] = fecha.split('-')

    return `${dia}/${mes}/${anio}`

}


export function esDiaLaboral(fecha) {

    if (!fecha) {

        return false

    }

    const dia = new Date(`${fecha}T12:00:00Z`).getUTCDay()

    return dia >= 1 && dia <= 5

}


export function esHorarioVencido(fecha, hora) {

    const fechaHora = `${fecha}T${hora.slice(0, 5)}:00`

    return fechaHora <= obtenerFechaHoraActual()

}


export function obtenerHorariosAtencion() {

    const horarios = []

    const franjas = [

        { inicio: 9, fin: 12 },

        { inicio: 15, fin: 18 }

    ]

    for (const franja of franjas) {

        for (
            let hora = franja.inicio;
            hora < franja.fin;
            hora++
        ) {

            for (
                let minuto = 0;
                minuto < 60;
                minuto += 5
            ) {

                const horas = String(hora).padStart(2, '0')

                const minutos = String(minuto).padStart(2, '0')

                horarios.push(`${horas}:${minutos}`)

            }

        }

    }

    return horarios

}

export function horasRestantesTurno(disponibilidad, ahora = Date.now()) {

    if (!disponibilidad?.fecha || !disponibilidad?.hora) {
        return 0
    }

    const hora = disponibilidad.hora.slice(0, 5)

    const fechaTurno = new Date(
        `${disponibilidad.fecha}T${hora}:00-03:00`
    )

    return (fechaTurno.getTime() - ahora) / 3600000

}


export function puedeGestionarTurno(turno, ahora = Date.now()) {

    return turno?.estado === 'pendiente'

        && horasRestantesTurno(
            turno.disponibilidad,
            ahora
        ) >= 24

}