const paths: Record<string, string> = {
  gear: 'M12 15.5a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7Z M19.4 13.5l1.6 1.2-2 3.4-1.9-.7a7.6 7.6 0 0 1-2 1.2L14.8 21h-4l-.3-2.4a7.6 7.6 0 0 1-2-1.2l-1.9.7-2-3.4 1.6-1.2a7.7 7.7 0 0 1 0-2.4L4.6 9.9l2-3.4 1.9.7a7.6 7.6 0 0 1 2-1.2L10.8 3h4l.3 2.4a7.6 7.6 0 0 1 2 1.2l1.9-.7 2 3.4-1.6 1.2a7.7 7.7 0 0 1 0 2.4Z',
  camera: 'M4 8h3l1.6-2.4h6.8L17 8h3v11H4Z M12 16.5a3.5 3.5 0 1 0 0-7 3.5 3.5 0 0 0 0 7Z',
  dice: 'M5 4h14a1 1 0 0 1 1 1v14a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1Z M8.5 8.5h.01 M15.5 8.5h.01 M12 12h.01 M8.5 15.5h.01 M15.5 15.5h.01',
  restart: 'M4 12a8 8 0 1 0 2.4-5.7 M4 4v4.5h4.5',
  expand: 'M4 9V4h5 M20 9V4h-5 M4 15v5h5 M20 15v5h-5',
  close: 'M6 6l12 12 M18 6 6 18',
  share: 'M12 15V3 M7.5 7.5 12 3l4.5 4.5 M5 12v8h14v-8',
  download: 'M12 3v12 M7.5 10.5 12 15l4.5-4.5 M5 20h14',
  trash: 'M4 7h16 M9 7V4h6v3 M6.5 7l1 13h9l1-13',
  send: 'M4 12 20 4l-5 16-3-7Z M12 13l8-9',
  wrench: 'M14.5 6.5a4 4 0 0 0 5 5L12 19a2.1 2.1 0 1 1-3-3l7.5-7.5a4 4 0 0 0-2-2Z',
  save: 'M5 4h11l3 3v13H5Z M8 4v5h7V4 M8 20v-6h8v6',
  key: 'M14.5 13.5a5 5 0 1 0-4-4L3 17v4h4v-2h2v-2h2l1.5-1.5 M16 7.5h.01',
}

export function Icon({ name, size = 20 }: { name: keyof typeof paths; size?: number }) {
  return (
    <svg className="ico" width={size} height={size} viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" strokeWidth={2} strokeLinecap="round" strokeLinejoin="round">
      <path d={paths[name]} />
    </svg>
  )
}
