const s = { fill: 'none', stroke: 'currentColor', strokeWidth: 2, strokeLinecap: 'round' as const, strokeLinejoin: 'round' as const }

export const Check = () => (
  <svg viewBox="0 0 24 24" {...s} strokeWidth={3}><path d="M5 12.5l4.5 4.5L19 7.5" /></svg>
)
export const Close = () => (
  <svg viewBox="0 0 24 24" {...s}><path d="M6 6l12 12M18 6L6 18" /></svg>
)
export const ShopIcon = () => (
  <svg viewBox="0 0 24 24" {...s}><path d="M4 8h16l-1.2 11.2a2 2 0 0 1-2 1.8H7.2a2 2 0 0 1-2-1.8L4 8z" /><path d="M8.5 8V6.5a3.5 3.5 0 0 1 7 0V8" /></svg>
)
export const StatsIcon = () => (
  <svg viewBox="0 0 24 24" {...s}><path d="M5 20V11M12 20V4M19 20v-6" /></svg>
)
export const MeIcon = () => (
  <svg viewBox="0 0 24 24" {...s}><circle cx="12" cy="8" r="4" /><path d="M4 21c1.5-4 4.5-6 8-6s6.5 2 8 6" /></svg>
)
