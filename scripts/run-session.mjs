import { readdirSync, existsSync } from 'node:fs'
import { spawn } from 'node:child_process'
import { basename, join, resolve } from 'node:path'

const root = resolve(import.meta.dirname, '..')
const sessionsDir = join(root, 'sessions')

function listSessions() {
  if (!existsSync(sessionsDir)) return []
  const entries = readdirSync(sessionsDir, { withFileTypes: true })
  const sessions = []

  for (const entry of entries) {
    if (entry.isFile() && entry.name.endsWith('.md')) {
      sessions.push({
        id: basename(entry.name, '.md'),
        file: join(sessionsDir, entry.name),
      })
    } else if (entry.isDirectory()) {
      const nested = join(sessionsDir, entry.name, 'slides.md')
      if (existsSync(nested)) {
        sessions.push({
          id: entry.name,
          file: nested,
        })
      }
    }
  }

  return sessions.sort((a, b) => a.id.localeCompare(b.id, undefined, { numeric: true }))
}

function resolveSession(query, sessions) {
  if (!query) {
    if (sessions.length === 1) return sessions[0]
    console.error('Please specify a session number or name.\n')
    printSessions(sessions)
    process.exit(1)
  }

  // Direct file path
  const asPath = resolve(root, query)
  if (existsSync(asPath) && asPath.endsWith('.md')) {
    return { id: basename(asPath, '.md'), file: asPath }
  }

  // Exact id match (e.g. "003-scalability")
  const exact = sessions.find((s) => s.id === query)
  if (exact) return exact

  // Numeric prefix match (e.g. "3" or "003" -> "003-scalability")
  if (/^\d+$/.test(query)) {
    const num = Number(query)
    const byNum = sessions.find((s) => {
      const m = s.id.match(/^(\d+)(?:-|$)/)
      return m && Number(m[1]) === num
    })
    if (byNum) return byNum
  }

  // Substring match (e.g. "scalability")
  const matches = sessions.filter((s) => s.id.toLowerCase().includes(query.toLowerCase()))
  if (matches.length === 1) return matches[0]

  if (matches.length > 1) {
    console.error(`Multiple sessions match "${query}":`)
    printSessions(matches)
  } else {
    console.error(`Session "${query}" not found.\n`)
    printSessions(sessions)
  }
  process.exit(1)
}

function printSessions(sessions) {
  if (sessions.length === 0) {
    console.log('No sessions found in sessions/.')
    return
  }
  console.log('Available sessions:')
  for (const s of sessions) {
    console.log(`  - ${s.id}`)
  }
}

const [, , mode, ...rest] = process.argv
const sessions = listSessions()

if (mode === 'list') {
  printSessions(sessions)
  process.exit(0)
}

if (mode !== 'dev' && mode !== 'build') {
  console.error('Usage: node scripts/run-session.mjs <dev|build|list> [session] [...slidevArgs]')
  process.exit(1)
}

const hasQuery = rest[0] && !rest[0].startsWith('-')
const query = hasQuery ? rest[0] : undefined
const extraArgs = hasQuery ? rest.slice(1) : rest
const session = resolveSession(query, sessions)

const slidevArgs =
  mode === 'dev'
    ? [session.file, '--open', '--port', '3030', '--remote', ...extraArgs]
    : ['build', session.file, '--out', join(root, 'dist', session.id), ...extraArgs]

const bin = join(root, 'node_modules', '.bin', 'slidev')
const child = spawn(bin, slidevArgs, { stdio: 'inherit', cwd: root })
child.on('exit', (code) => process.exit(code ?? 0))
