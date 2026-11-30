"""Static chart markup for admitted evaluation measurements; no URLs or scripts.

HTML text is escaped. Plot geometry is emitted only from validated numbers,
never from a source string. Each graphic has equivalent adjacent HTML values.
"""
from math import ceil, floor, isfinite, log10
import re
from html import escape


def measurement(value):
    return (type(value) in (int, float) and 0 <= value <= 1e15 and isfinite(value))



def chart_text(value):
    # Zola treats a blank line as a raw-HTML block boundary.
    return escape(" ".join(str(value).split()))

def exact(value):
    return f"{value:,}"


def axis(values, *, counts=False):
    """Four equal, labeled intervals; count ticks stay integral."""
    high = max(values)
    if not high:
        return tuple(range(5)) if counts else (0, .25, .5, .75, 1)
    raw = high / 4
    if not raw:  # subnormal samples do not need a subnormal display scale
        return (0, .25, .5, .75, 1)
    scale = 10.0 ** max(-300, floor(log10(raw)))
    step = next((candidate * scale for candidate in (1, 2, 2.5, 5, 10)
                 if candidate * scale >= raw), 10 * scale)
    if counts:
        step = ceil(step)
    return tuple(step * i for i in range(5))


def _tick(value):
    if not value:
        return '0'
    if value < .001:
        return f'{value:.5g}'
    return f'{value:,.10f}'.rstrip('0').rstrip('.')


def _ticks(ticks):
    return '<div class="lab-plot-ticks" aria-hidden="true">' + ''.join(
        f'<span>{_tick(t)}</span>' for t in ticks) + '</div>'


def _guide():
    return '<span class="lab-plot-grid" aria-hidden="true">' + '<i></i>' * 5 + '</span>'


def capability_chart(categories, title, denominator, exclusions, source=""):
    rows = [(name, c) for name, c in categories.items() if c['scored']]
    if len(rows) < 2:
        return []
    ticks = axis([c['scored'] for _, c in rows], counts=True)
    scale = ticks[-1]
    out = ['<figure class="lab-chart lab-capability">',
           f'<figcaption><strong>{chart_text(title)}</strong><span>{chart_text(denominator)}</span>'
           + (f'<span class="lab-chart-source">{chart_text(source)}</span>' if source else '') + '</figcaption>',
           '<div class="lab-chart-legend"><span class="lab-key-pass">PASS</span>'
           '<span class="lab-key-fail">FAIL</span><span class="lab-axis-unit">Scored checks per category</span></div>',
           '<ul class="lab-cap-list">']
    for name, c in rows:
        name = chart_text(name.replace('_', ' ').capitalize())
        passed, failed, n = (c[k] for k in ('pass', 'fail', 'scored'))
        not_scored = c['measured'] - n
        out.append(f'<li><span class="lab-cap-name">{name}</span><span class="lab-cap-scale">{_guide()}'
                   f'<svg aria-hidden="true" focusable="false" viewBox="0 0 {scale} 10" preserveAspectRatio="none">'
                   f'<rect class="lab-bar-pass" width="{passed}" height="10"/>'
                   f'<rect class="lab-bar-fail" x="{passed}" width="{failed}" height="10"/></svg></span>'
                   f'<span class="lab-cap-count"><b>{passed}</b> PASS · <b>{failed}</b> FAIL · {n} scored'
                   + (f'<small>{not_scored} measured, not scored</small>' if not_scored else '') + '</span></li>')
    out += ['</ul>', f'<div class="lab-cap-axis">{_ticks(ticks)}</div>']
    if exclusions:
        out.append(f'<p class="lab-chart-note">{chart_text(exclusions)}</p>')
    return [*out, '</figure>', '']


def repeat_charts(rows, caption):
    """Each tuple is a workload label, its conditions, and measured metric rows."""
    panels = {}
    for label, conditions, metrics in rows:
        for title, unit, method, values in metrics:
            panels.setdefault((title, unit, method), []).append((label, conditions, values))
    if not panels:
        return []
    out = [f'<p class="lab-chart-note">{chart_text(caption)} Each dot is an observation; '
           'vertical offsets only separate repeats.</p>', '<div class="lab-chart-grid">']
    exact_rows = []
    for (title, unit, method), data in panels.items():
        ticks = axis([v for _, _, samples in data for v in samples])
        high = ticks[-1]
        out.extend(['<figure class="lab-chart lab-repeat-chart">',
                    f'<figcaption><strong>{chart_text(title)}</strong><span>{chart_text(method)} · {chart_text(unit)}</span></figcaption>',
                    '<ul class="lab-repeat-list">'])
        for label, condition, samples in data:
            human_unit = chart_text(unit)
            human_label = chart_text(label)
            lo, hi = min(samples), max(samples)
            # Keep tiny observed differences in the visible endpoints as well as the exact list.
            value = f'{lo:,.4g}' if lo == hi else f'{lo:,.4g}–{hi:,.4g}'
            if lo != hi and f'{lo:,.4g}' == f'{hi:,.4g}':
                value = f'{exact(lo)}–{exact(hi)}'
            lane_count = min(len(samples), 5)
            dots = ''.join(f'<i style="--plot-x:{v / high:.12%};--plot-y:{(i % lane_count + 1) / (lane_count + 1):.12%}"></i>'
                           for i, v in enumerate(samples))
            bounds = f'<b style="--plot-x:{lo / high:.12%};--plot-width:{(hi-lo) / high:.12%}"></b>' if lo != hi else ''
            out.append(f'<li><span class="lab-repeat-label">{human_label}</span>'
                       f'<span class="lab-repeat-value">{value} {human_unit} · n={len(samples)}</span>'
                       + (f'<small>{chart_text(condition)}</small>' if condition else '')
                       + f'<span class="lab-repeat-track" aria-hidden="true">{_guide()}{bounds}{dots}</span></li>')
            exact_rows.append(f'<li><strong>{chart_text(title)} · {human_label}</strong> ({chart_text(method)}): '
                              + ', '.join(exact(v) for v in samples) + f' {human_unit}</li>')
        out.extend(['</ul>', _ticks(ticks), '</figure>'])
    return [*out, '</div>', '<details class="lab-chart-values"><summary>Exact plotted observations</summary><ul>',
            *exact_rows, '</ul></details>', '']


def occupied_timings(perf):
    """Published occupied workload keys name rungs, not exact processed input."""
    rows = {}
    for key, value in perf.items():
        if (m := re.fullmatch(r'occupied_([1-9][0-9]{0,5})k_(decode_tps|ttft_s)', key)) and measurement(value):
            rows.setdefault(int(m[1]), {})[m[2]] = value
    return sorted(rows.items())


def context_charts(perf):
    rows = occupied_timings(perf)
    metrics = [('decode_tps', 'Generation throughput', 'tok/s'), ('ttft_s', 'Time to first token', 's')]
    panels = [(title, unit, [(rung, values[key]) for rung, values in rows if key in values])
              for key, title, unit in metrics]
    if not any(len(data) >= 2 for _, _, data in panels):
        return [], set()
    out = ['<p class="lab-chart-note">Occupied-context workloads. The horizontal labels are recorded workload rungs, '
           'not exact input sizes. Admission and generation do not establish useful context.</p>',
           '<div class="lab-chart-grid lab-context-charts">']
    plotted = set()
    for (key, _, _), (title, unit, data) in zip(metrics, panels):
        if len(data) < 2:
            continue
        plotted.add(key)
        ticks = axis([v for _, v in data])
        out.extend(['<figure class="lab-chart lab-context-chart">',
                    f'<figcaption><strong>{title}</strong><span>{unit} · recorded workload timing</span></figcaption>',
                    '<div class="lab-context-plot">', _ticks(ticks), '<ul>'])
        for rung, value in data:
            out.append(f'<li><span class="lab-context-column">{_guide()}<span class="lab-context-stem" '
                       f'style="--plot-height:{value / ticks[-1]:.12%}">'
                       f'<span>{exact(value)} {unit}</span></span></span><strong>{rung}K</strong></li>')
        out.extend(['</ul></div>', '</figure>'])
    return [*out, '</div>', ''], plotted
