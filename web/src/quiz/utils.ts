// Simple seeded shuffle (Fisher-Yates)
export function shuffle<T>(array: T[], seed: number): T[] {
  const arr = [...array]
  let rng = seed
  for (let i = arr.length - 1; i > 0; i--) {
    rng = (rng * 1103515245 + 12345) & 0x7fffffff
    const j = rng % (i + 1)
    const tmp = arr[i]
    arr[i] = arr[j]!
    arr[j] = tmp!
  }
  return arr
}

export function unique<T>(array: T[]): T[] {
  return Array.from(new Set(array))
}
