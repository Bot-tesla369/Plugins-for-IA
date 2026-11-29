import { expect, mock, test } from 'claude-code/testing'

const BAND = {
  plugin: 'plan-usage',
  component: 'AbovePrompt',
  props: {
    hasSurvey: false,
    isCollapsed: false,
    isWorking: false,
    maxRows: 20,
    bodyColumns: 100,
    scroll: { offset: 0, bodyRows: 19 },
    view: {},
  },
} as const

const NOW = Date.parse('2026-11-29T12:00:00Z')

test('muestra el consumo y el restablecimiento en terminal y escritorio', async ($, on) => {
  const clock = mock.clock(on, { now: NOW })
  mock.store(on)
  on('command.register', () => ({ value: { command: 'uso' } }))
  on('session.usage', () => ({
    value: {
      startedAt: NOW,
      context: { window: 200000 },
      rateLimits: [
        { kind: 'five_hour', percentUsed: 38.4, resetsAt: '2026-11-29T14:14:00Z' },
        { kind: 'seven_day', percentUsed: 64, resetsAt: '2026-11-28T00:00:00Z' },
      ],
    },
  }))
  on('session.start', (_, e) => ({ cwd: e.cwd }))

  await $.session.start({ cwd: '/', surface: 'desktop', isInteractive: true })

  for (const surface of ['terminal', 'desktop'] as const) {
    const ui = await $.ui.mount({ ...BAND, surface })
    // Terminal and desktop draw each Progress as a Box of Text.
    const shown = JSON.stringify(await ui.drawn())

    expect(shown).toContain('38 % usado · queda 62 % · se restablece en 2 h 14 min')
    expect(shown).toContain('restablecido')
    await ui.unmount()
  }

  // The countdown moves on its own, one minute at a time.
  await clock.advance(60_000)
  const ui = await $.ui.mount({ ...BAND, surface: 'desktop' })
  expect(JSON.stringify(await ui.drawn())).toContain('en 2 h 13 min')
  await ui.unmount()
})
