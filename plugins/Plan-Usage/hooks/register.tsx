import { atom, read, update } from 'claude-code'
import type { EngineInterface, Register } from 'claude-code'

import type { Limit, Reading } from '../types'

const reading = atom({ plugin: 'plan-usage', key: 'reading' } as const, null)
const now = atom({ plugin: 'plan-usage', key: 'now' } as const, 0)
const isHidden = atom({ plugin: 'plan-usage', key: 'isHidden' } as const, false)

const NAMES: Record<string, string> = {
  five_hour: '5 horas',
  seven_day: 'Semanal',
  spend_limit: 'Gasto',
}
const DAYS = ['dom', 'lun', 'mar', 'mié', 'jue', 'vie', 'sáb']

const two = (n: number) => String(n).padStart(2, '0')

function timeLeft(ms: number): string {
  const minutes = Math.max(1, Math.ceil(ms / 60_000))
  const days = Math.floor(minutes / 1440)
  const hours = Math.floor((minutes % 1440) / 60)

  if (days > 0) return `${days} d ${hours} h`
  if (hours > 0) return `${hours} h ${minutes % 60} min`
  return `${minutes} min`
}

function describe(limit: Limit, at: number) {
  const name = NAMES[limit.kind] ?? limit.kind
  const reset = limit.resetsAt ? Date.parse(limit.resetsAt) : NaN

  // A reading older than its window's reset says nothing about the new window.
  if (reset <= at) {
    return { name, used: 0, text: 'restablecido · se actualiza con tu próxima respuesta' }
  }

  const used = Math.round(limit.percentUsed)
  let text = `${used} % usado · queda ${Math.max(0, 100 - used)} %`

  if (!Number.isNaN(reset)) {
    const date = new Date(reset)
    const clock = `${two(date.getHours())}:${two(date.getMinutes())}`
    const day = `${DAYS[date.getDay()]} ${date.getDate()}/${date.getMonth() + 1}`
    text += ` · se restablece en ${timeLeft(reset - at)} (${day}, ${clock})`
  }

  return { name, used, text }
}

// Keeps the newest of what this session saw and what any other one saved.
async function adopt($: EngineInterface) {
  const saved = (await $.store.get('reading')) as Reading | undefined
  if (saved) {
    await update($, reading, old => (old && old.readAt >= saved.readAt ? old : saved))
  }
  const at = await $.clock.now()
  await update($, now, () => at)
}

async function save($: EngineInterface, limits: readonly Limit[]) {
  if (limits.length === 0) return
  const fresh: Reading = { limits: [...limits], readAt: await $.clock.now() }
  await $.store.set('reading', fresh)
  await update($, reading, () => fresh)
  await update($, now, () => fresh.readAt)
}

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    await $.command.register({
      name: 'uso',
      description: 'Muestra el uso de tu plan (/uso ocultar para quitarlo)',
    })
    await adopt($)
    await save($, (await $.session.usage()).rateLimits)
    $.clock.every(60_000, () => void adopt($))

    return next(e)
  })

  on('session.measure', async ($, e, next) => {
    if (e.changed.includes('rateLimits')) {
      await save($, e.rateLimits)
    }

    return next(e)
  })

  on('command.run', { command: 'uso' }, async ($, e) => {
    if (e.args.trim() === 'ocultar') {
      await update($, isHidden, () => true)
      return { text: 'Uso del plan oculto. Escribe /uso para mostrarlo.' }
    }

    await update($, isHidden, () => false)
    await save($, (await $.session.usage()).rateLimits)
    await adopt($)
    const current = await read($, reading)

    if (current === null) {
      return {
        text: 'Aún no hay datos del plan. Aparecen después de la primera respuesta de Claude (requiere una suscripción).',
      }
    }

    const at = await read($, now)
    const lines = current.limits.map(limit => {
      const { name, text } = describe(limit, at)
      return `${name}: ${text}`
    })

    return { text: lines.join('\n') }
  })

  on('ui.render', { component: 'AbovePrompt' }, async ($, e, next) => {
    const current = await read($, reading)
    const at = await read($, now)

    if (e.props.hasSurvey || current === null || (await read($, isHidden))) {
      return next(e)
    }

    const { Box, Button, Progress } = $.ui.resolve(e)

    return (
      <Box flexDirection="column">
        {current.limits.map(limit => {
          const { name, used, text } = describe(limit, at)
          return <Progress label={name} value={used} max={100} valueText={text} />
        })}
        <Box>
          <Button
            key="hide"
            label="Ocultar uso"
            onPress={() => update($, isHidden, () => true)}
          />
        </Box>
      </Box>
    )
  })
}
