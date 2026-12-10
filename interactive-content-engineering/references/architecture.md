# Interactive document architecture

## Example contract (illustrative, not a mandatory wire format)

```yaml
type: component
id: beats-01
component: music.wave-superposition
version: 1
props:
  frequenciesHz: [440, 444]
  amplitudes: [0.5, 0.5]
  durationSeconds: 4
  displayTimeScale: 0.01
controls: [frequency, amplitude, playback]
fallback:
  caption: Two nearby frequencies produce a 4 Hz beat envelope.
  asset: media/beats-01.svg
```

Validate IDs, versions, ranges, finite numbers, array lengths and allowed controls. Calculate the beat frequency and generate the static diagram from the domain model. The renderer owns event handlers; the descriptor does not contain executable code. Do not hardcode the example into the component.

## Architecture options

| Surface | Candidate | Criterion |
|---|---|---|
| Authored article/book | Markdown directives, Quarto/Pandoc filters, typed registry | Portable source, reproducible build, fallback export |
| Web UI | Existing framework (Svelte, React, Lit or DOM) | Reuse, hydration, accessibility and bundle cost |
| Declarative agent UI | json-render or A2UI | Catalog validation, renderer support, streaming, state/actions |
| Cross-host agent widget | MCP Apps | Sandbox, host capability and explicit action boundaries |
| Scientific diagrams | SVG, D3, Observable Plot, JSXGraph | Geometry, semantics, density |
| Continuous simulation | Canvas 2D, requestAnimationFrame, Web Audio clock | Frame time, synchronization, disposal |
| Offline animation | Manim/Motion Canvas, FFmpeg | Reproducibility, file size, static alternatives |
| Print | Typst and generated SVG/PNG | Shared model, legibility, provenance |

Compare against a minimal local registry before adopting generative UI protocols. Do not use vendor wire formats as the domain model; use adapters and report unsupported features explicitly.

## Evaluation cases

- A static comparison: use a table instead of unnecessary interactivity.
- Musical beats: changing frequencies recomputes absolute difference, labels and audio without inference; test identical frequencies, mute and pause.
- Mathematical plot: zoom and keyboard controls; static snapshot uses the same coordinate model.
- Invalid descriptor: reject unknown IDs, unsafe URLs, unbounded arrays, NaN, unexpected properties and unauthorized actions.
- Mobile/reduced motion: useful static state, no autoplay, controls reachable; offscreen/disposed widgets do not consume continuous processing.
- Clinical educational curve: explicit units and assumptions, independently checked calculations and no implication of diagnostic validation.

## References

- https://agentskills.io/specification
- https://github.com/a2ui-project/a2ui
- https://github.com/vercel-labs/json-render
- https://modelcontextprotocol.io/extensions/apps/overview
- https://observablehq.com/plot/
- https://d3js.org/
- https://jsxgraph.org/
- https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API
- https://www.w3.org/WAI/standards-guidelines/wcag/
