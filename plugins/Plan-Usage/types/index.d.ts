export type Limit = { kind: string; percentUsed: number; resetsAt?: string }

export type Reading = { limits: Limit[]; readAt: number }

declare module 'claude-code' {
  interface PluginState {
    'plan-usage': { reading: Reading | null; now: number; isHidden: boolean }
  }
}
