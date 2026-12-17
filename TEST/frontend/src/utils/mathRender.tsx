import React from 'react'
import katex from 'katex'

function renderInlineLatexAndMarkdown(text: string): string {
  // escape raw html first while preserving latex & inline formatting
  const placeholders: string[] = []
  const stash = (html: string) => {
    const idx = placeholders.length
    placeholders.push(html)
    return `@@KTX_${idx}@@`
  }

  let s = text
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')

  // display math $$...$$
  s = s.replace(/\$\$([\s\S]+?)\$\$/g, (_m, expr: string) => {
    try {
      const rendered = katex.renderToString(expr.trim(), {
        displayMode: true,
        throwOnError: false,
        strict: false,
      })
      return stash(`<div class="my-2 overflow-x-auto">${rendered}</div>`)
    } catch {
      return stash(`<code>${expr}</code>`)
    }
  })

  // inline math $...$
  s = s.replace(/\$([^$\n]+?)\$/g, (_m, expr: string) => {
    try {
      const rendered = katex.renderToString(expr.trim(), {
        displayMode: false,
        throwOnError: false,
        strict: false,
      })
      return stash(rendered)
    } catch {
      return stash(`<code>${expr}</code>`)
    }
  })

  // bold **...**
  s = s.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
  // italic *...*
  s = s.replace(/(^|[^*])\*([^*\n]+)\*/g, '$1<em>$2</em>')
  // inline code `...`
  s = s.replace(
    /`([^`]+)`/g,
    '<code class="px-1 py-0.5 bg-slate-100 border border-slate-200 rounded text-[0.88em] font-mono">$1</code>'
  )

  return s.replace(/@@KTX_(\d+)@@/g, (_m, idx) => placeholders[Number(idx)] ?? '')
}

function renderMathToken(expr: string): string {
  const clean = expr.trim()
  if (!clean) return ''
  try {
    return katex.renderToString(clean, {
      displayMode: false,
      throwOnError: false,
      strict: false,
    })
  } catch {
    return `<code>${clean}</code>`
  }
}

type Tier = 'top' | 'bottom' | 'mid' | 'arrow'

interface BbtSpec {
  xLabel: string
  fprimeLabel: string
  fxLabel: string | null
  xCells: string[]
  fprimeCells: string[]
  fxCells: string[] | null
  fxTiers: Array<[Tier, Tier | null]>
  discontinuityCols: Set<number>
}

function stripDollar(cell: string): string {
  const s = cell.trim()
  if (s.startsWith('$') && s.endsWith('$') && s.length >= 2) {
    return s.slice(1, -1).trim()
  }
  return s
}

function isDoubleBar(tok: string): boolean {
  const t = stripDollar(tok).replace(/\s+/g, '')
  return t === '\\Vert' || t === '\\parallel' || t === '\\|\\|' || t === '||'
}

function splitDiscontinuityValue(raw: string): [string, string] | null {
  const s = stripDollar(raw)
  for (const sep of ['\\Vert', '\\parallel', '\\|\\|', '||']) {
    const idx = s.indexOf(sep)
    if (idx !== -1) {
      const lPart = s.slice(0, idx).replace(/\\ /g, ' ').trim().replace(/\\+$/, '').trim()
      const rPart = s.slice(idx + sep.length).replace(/\\ /g, ' ').trim().replace(/^\\+/, '').trim()
      return [lPart, rPart]
    }
  }
  return null
}

function parseBbtTable(headers: string[], rows: string[][]): BbtSpec | null {
  if (headers.length < 4 || rows.length < 1 || rows.length > 2) return null
  const h0 = stripDollar(headers[0]).replace(/\s+/g, '').toLowerCase()
  const r1_0 = stripDollar(rows[0][0]).replace(/\s+/g, '').toLowerCase()
  if (h0 !== 'x') return null
  if (!["f'(x)", "y'", "g'(x)", "h'(x)"].some((k) => r1_0.includes(k))) return null

  const ncols = headers.length
  const xCells = headers.slice(1, ncols).map(stripDollar)
  const fprimeCells = rows[0].slice(1, ncols).map(stripDollar)
  while (fprimeCells.length < ncols - 1) fprimeCells.push('')

  const discontinuityCols = new Set<number>()
  fprimeCells.forEach((val, idx) => {
    if (isDoubleBar(val)) discontinuityCols.add(idx)
  })

  let fxLabel: string | null = null
  let fxCells: string[] | null = null
  const fxTiers: Array<[Tier, Tier | null]> = []

  if (rows.length === 2) {
    fxLabel = stripDollar(rows[1][0])
    fxCells = rows[1].slice(1, ncols).map(stripDollar)
    while (fxCells.length < ncols - 1) fxCells.push('')

    const tierFromIncoming = (arr: string): Tier => {
      if (arr === '\\nearrow') return 'top'
      if (arr === '\\searrow') return 'bottom'
      return 'mid'
    }
    const tierFromOutgoing = (arr: string): Tier => {
      if (arr === '\\searrow') return 'top'
      if (arr === '\\nearrow') return 'bottom'
      return 'mid'
    }

    const nData = fxCells.length
    for (let idx = 0; idx < nData; idx += 1) {
      const cell = fxCells[idx]
      if (cell === '\\nearrow' || cell === '\\searrow') {
        fxTiers.push(['arrow', null])
        continue
      }
      const leftArrow = idx > 0 ? fxCells[idx - 1] : ''
      const rightArrow = idx + 1 < nData ? fxCells[idx + 1] : ''
      if (discontinuityCols.has(idx)) {
        fxTiers.push([tierFromIncoming(leftArrow), tierFromOutgoing(rightArrow)])
      } else {
        const tIn = tierFromIncoming(leftArrow)
        const tOut = tierFromOutgoing(rightArrow)
        fxTiers.push([tIn !== 'mid' ? tIn : tOut, null])
      }
    }
  }

  return {
    xLabel: stripDollar(headers[0]),
    fprimeLabel: stripDollar(rows[0][0]),
    fxLabel,
    xCells,
    fprimeCells,
    fxCells,
    fxTiers,
    discontinuityCols,
  }
}

function renderBbtBlock(spec: BbtSpec, key: string): React.ReactNode {
  const nData = spec.xCells.length
  const colWidths: string[] = []
  for (let idx = 0; idx < nData; idx += 1) {
    const isArrow =
      (spec.fxCells !== null && (spec.fxCells[idx] === '\\nearrow' || spec.fxCells[idx] === '\\searrow')) ||
      (!spec.xCells[idx] && (spec.fprimeCells[idx] === '+' || spec.fprimeCells[idx] === '-'))
    if (isArrow) {
      colWidths.push('minmax(54px, 1fr)')
    } else if (spec.discontinuityCols.has(idx)) {
      colWidths.push('minmax(66px, auto)')
    } else {
      colWidths.push('minmax(30px, auto)')
    }
  }
  const gridTemplateColumns = `50px ${colWidths.join(' ')}`
  const r2Class = spec.fxCells !== null ? 'tkz-lbl tkz-r2' : 'tkz-lbl tkz-r2 tkz-last'

  return (
    <div key={key} className="overflow-x-auto my-2">
      <div className="tkz-bbt" style={{ gridTemplateColumns }}>
        <div className="tkz-lbl tkz-r1" dangerouslySetInnerHTML={{ __html: renderMathToken(spec.xLabel) }} />
        {spec.xCells.map((xv, idx) => (
          <div
            key={`x-${idx}`}
            className="tkz-cell tkz-r1"
            dangerouslySetInnerHTML={{ __html: xv ? renderMathToken(xv) : '' }}
          />
        ))}

        <div className={r2Class} dangerouslySetInnerHTML={{ __html: renderMathToken(spec.fprimeLabel) }} />
        {spec.fprimeCells.map((fp, idx) => {
          const baseCls = `tkz-cell tkz-r2${spec.fxCells === null ? ' tkz-last' : ''}`
          if (spec.discontinuityCols.has(idx)) {
            return (
              <div key={`fp-${idx}`} className={`${baseCls} tkz-dbar-cell`}>
                <svg className="tkz-dbar" viewBox="0 0 12 30" preserveAspectRatio="none" aria-hidden="true">
                  <line x1="4.5" y1="0" x2="4.5" y2="30" stroke="#0f172a" strokeWidth="1" />
                  <line x1="7.5" y1="0" x2="7.5" y2="30" stroke="#0f172a" strokeWidth="1" />
                </svg>
              </div>
            )
          }
          return (
            <div
              key={`fp-${idx}`}
              className={baseCls}
              dangerouslySetInnerHTML={{ __html: fp ? renderMathToken(fp) : '' }}
            />
          )
        })}

        {spec.fxCells !== null && spec.fxLabel !== null && (
          <>
            <div className="tkz-lbl tkz-r3 tkz-last" dangerouslySetInnerHTML={{ __html: renderMathToken(spec.fxLabel) }} />
            {spec.fxCells.map((fv, idx) => {
              if (fv === '\\nearrow') {
                return (
                  <div key={`fx-${idx}`} className="tkz-cell tkz-r3 tkz-last tkz-arrow-cell">
                    <svg className="tkz-arrow" viewBox="0 0 100 68" preserveAspectRatio="none" aria-hidden="true">
                      <line x1="6" y1="56" x2="90" y2="14" stroke="#0f172a" strokeWidth="1.3" vectorEffect="non-scaling-stroke" />
                      <polygon points="95,11.5 85.5,12.2 88.2,15.0 88.7,18.8" fill="#0f172a" />
                    </svg>
                  </div>
                )
              }
              if (fv === '\\searrow') {
                return (
                  <div key={`fx-${idx}`} className="tkz-cell tkz-r3 tkz-last tkz-arrow-cell">
                    <svg className="tkz-arrow" viewBox="0 0 100 68" preserveAspectRatio="none" aria-hidden="true">
                      <line x1="6" y1="12" x2="90" y2="54" stroke="#0f172a" strokeWidth="1.3" vectorEffect="non-scaling-stroke" />
                      <polygon points="95,56.5 88.7,49.2 88.2,53.0 85.5,55.8" fill="#0f172a" />
                    </svg>
                  </div>
                )
              }
              if (spec.discontinuityCols.has(idx)) {
                const split = splitDiscontinuityValue(fv)
                const [tL, tR] = spec.fxTiers[idx]
                const lHtml = split ? renderMathToken(split[0]) : ''
                const rHtml = split ? renderMathToken(split[1]) : ''
                return (
                  <div key={`fx-${idx}`} className="tkz-cell tkz-r3 tkz-last tkz-dbar-cell">
                    <svg className="tkz-dbar" viewBox="0 0 12 68" preserveAspectRatio="none" aria-hidden="true">
                      <line x1="4.5" y1="0" x2="4.5" y2="68" stroke="#0f172a" strokeWidth="1" />
                      <line x1="7.5" y1="0" x2="7.5" y2="68" stroke="#0f172a" strokeWidth="1" />
                    </svg>
                    <span className={`tkz-lim-l tkz-tier-${tL}`} dangerouslySetInnerHTML={{ __html: lHtml }} />
                    <span className={`tkz-lim-r tkz-tier-${tR ?? 'mid'}`} dangerouslySetInnerHTML={{ __html: rHtml }} />
                  </div>
                )
              }
              const [tNode] = spec.fxTiers[idx]
              return (
                <div key={`fx-${idx}`} className="tkz-cell tkz-r3 tkz-last tkz-val-cell">
                  <span className={`tkz-tier-${tNode}`} dangerouslySetInnerHTML={{ __html: fv ? renderMathToken(fv) : '' }} />
                </div>
              )
            })}
          </>
        )}
      </div>
    </div>
  )
}

export const MathText: React.FC<{ text: string; className?: string }> = ({ text, className }) => {
  const lines = text.split('\n')
  const blocks: React.ReactNode[] = []
  let i = 0

  while (i < lines.length) {
    const line = lines[i].trim()
    // detect markdown pipe table (used heavily in bbt and grouped statistics)
    if (line.startsWith('|') && i + 1 < lines.length && lines[i + 1].trim().startsWith('|') && lines[i + 1].includes('---')) {
      const tableLines: string[] = []
      while (i < lines.length && lines[i].trim().startsWith('|')) {
        tableLines.push(lines[i].trim())
        i += 1
      }
      const parseRow = (row: string) =>
        row
          .replace(/^\|/, '')
          .replace(/\|$/, '')
          .split(/(?<!\\)\|/)
          .map((c) => c.trim())

      const headerCells = parseRow(tableLines[0])
      const bodyRows = tableLines.slice(2).map(parseRow)
      const bbtSpec = parseBbtTable(headerCells, bodyRows)
      if (bbtSpec) {
        blocks.push(renderBbtBlock(bbtSpec, `bbt-${i}`))
        continue
      }

      blocks.push(
        <div key={`tbl-${i}`} className="overflow-x-auto my-2">
          <table className="exam-md-table">
            <thead>
              <tr>
                {headerCells.map((cell, ci) => (
                  <th key={ci} dangerouslySetInnerHTML={{ __html: renderInlineLatexAndMarkdown(cell) }} />
                ))}
              </tr>
            </thead>
            <tbody>
              {bodyRows.map((row, ri) => (
                <tr key={ri}>
                  {row.map((cell, ci) => (
                    <td key={ci} dangerouslySetInnerHTML={{ __html: renderInlineLatexAndMarkdown(cell) }} />
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )
      continue
    }

    if (!line) {
      i += 1
      continue
    }

    const paraLines: string[] = []
    while (i < lines.length && lines[i].trim() && !(lines[i].trim().startsWith('|') && i + 1 < lines.length && lines[i + 1].includes('---'))) {
      paraLines.push(lines[i].trim())
      i += 1
    }
    const joined = paraLines.join(' ')
    blocks.push(
      <p
        key={`p-${i}`}
        className="mb-1.5 last:mb-0 leading-relaxed"
        dangerouslySetInnerHTML={{ __html: renderInlineLatexAndMarkdown(joined) }}
      />
    )
  }

  return <div className={className}>{blocks}</div>
}
