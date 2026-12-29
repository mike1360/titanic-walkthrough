// Only Auto can step down. Keep an explicit choice stable during slow loads.
export function graphics(mode, touch, step = 0) {
  if (mode === 'ultra') return { near: 3.3, pixels: 5.5e6, scale: 1.5, samples: 4, mirrors: 3, ao: 1 }
  if (mode === 'smooth' || step >= 2) return { near: 1, pixels: 1.55e6, scale: 1, samples: 2, mirrors: 1, ao: 0 }
  if (touch || step === 1) return { near: 1.35, pixels: 2.1e6, scale: 1, samples: 2, mirrors: 1, ao: 1 }
  return { near: 2.4, pixels: 4e6, scale: 1.16, samples: 4, mirrors: 3, ao: 1 }
}
export function resolution(preset, width, height, dpr) {
  return Math.min(2, Math.max(dpr, preset.scale), Math.sqrt(preset.pixels / (width * height)))
}
export function fieldAngle(fov, zoom) {
  return zoom === 1 ? fov : Math.atan(Math.tan(fov * Math.PI / 360) / zoom) * 360 / Math.PI
}
export function orbitDistance(aspect, night) {
  return night ? 285 : Math.min(900, Math.max(214, 284 / aspect))
}
